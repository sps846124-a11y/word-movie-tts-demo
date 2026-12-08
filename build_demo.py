import asyncio
import json
import shutil
import re
import subprocess
from datetime import datetime
from pathlib import Path

import edge_tts

from render_gui import write_gui_data

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "lines.source.json"
CONFIG = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
WORK = ROOT / ".work"
STYLES = ["noir", "rom-com", "sci-fi", "thriller", "period"]
FFMPEG = shutil.which("ffmpeg")
FFPROBE = shutil.which("ffprobe")

if not FFMPEG or not FFPROBE:
    raise SystemExit("ffmpeg/ffprobe not found on PATH")


def run(cmd):
    result = subprocess.run(
        cmd,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if result.returncode != 0:
        detail = (result.stderr or result.stdout or "").strip()
        raise RuntimeError(f"command failed ({result.returncode}): {detail[-1200:]}")


def duration_seconds(path: Path) -> float:
    result = subprocess.run(
        [
            FFPROBE,
            "-v",
            "error",
            "-show_entries",
            "format=duration",
            "-of",
            "default=noprint_wrappers=1:nokey=1",
            str(path),
        ],
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=True,
    )
    return round(float(result.stdout.strip()), 3)


def rel(path: Path) -> str:
    return path.relative_to(ROOT).as_posix()


async def synthesize_line(line, word_dir: Path, index: int) -> Path:
    style = line["style"]
    if not re.fullmatch(r"[a-z0-9-]+", style):
        raise ValueError(f"unsafe style for filename: {style}")

    voice_entry = CONFIG["voice_map"][line["character"]]
    prosody = CONFIG["emotion_prosody"].get(
        line["emotion"], CONFIG["emotion_prosody"]["_default"]
    )
    segment_dir = word_dir / "segments"
    segment_dir.mkdir(parents=True, exist_ok=True)
    output = segment_dir / f"{index:02d}_{style}.mp3"

    last_error = None
    for attempt in range(1, 4):
        try:
            if output.exists():
                output.unlink()
            communicator = edge_tts.Communicate(
                line["line"],
                voice_entry["voice_id"],
                rate=prosody["rate"],
                pitch=prosody["pitch"],
                volume=prosody["volume"],
            )
            await communicator.save(str(output))
            if not output.exists() or output.stat().st_size < 1024:
                raise RuntimeError("TTS output missing or too small")
            return output
        except Exception as exc:
            last_error = exc
            if attempt < 3:
                await asyncio.sleep(2 * attempt)

    raise RuntimeError(f"TTS failed after 3 attempts: {last_error}")


def normalize_to_wav(source: Path, target: Path) -> None:
    run(
        [
            FFMPEG,
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            str(source),
            "-ar",
            str(CONFIG["sample_rate"]),
            "-ac",
            "1",
            "-c:a",
            "pcm_s16le",
            str(target),
        ]
    )


def make_silence(path: Path) -> None:
    run(
        [
            FFMPEG,
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-f",
            "lavfi",
            "-i",
            f"anullsrc=r={CONFIG['sample_rate']}:cl=mono",
            "-t",
            str(CONFIG["silence_seconds"]),
            "-c:a",
            "pcm_s16le",
            str(path),
        ]
    )


def concat_word(word: str, segments: list[Path], output: Path) -> float:
    word_work = WORK / word
    word_work.mkdir(parents=True, exist_ok=True)
    silence = WORK / "silence_0.5s.wav"
    if not silence.exists():
        make_silence(silence)

    normalized = []
    for index, segment in enumerate(segments, start=1):
        wav = word_work / f"segment_{index:02d}.wav"
        normalize_to_wav(segment, wav)
        normalized.append(wav)

    inputs = []
    for index, wav in enumerate(normalized):
        inputs.append(wav)
        if index < len(normalized) - 1:
            inputs.append(silence)

    list_file = word_work / "concat.txt"
    lines = [f"file '{path.as_posix().replace(chr(39), chr(39) + chr(92) + chr(39) + chr(39))}'" for path in inputs]
    list_file.write_text("\n".join(lines) + "\n", encoding="utf-8")

    joined_wav = word_work / "joined.wav"
    output.parent.mkdir(parents=True, exist_ok=True)
    run(
        [
            FFMPEG,
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-f",
            "concat",
            "-safe",
            "0",
            "-i",
            str(list_file),
            "-c:a",
            "pcm_s16le",
            str(joined_wav),
        ]
    )
    run(
        [
            FFMPEG,
            "-y",
            "-hide_banner",
            "-loglevel",
            "error",
            "-i",
            str(joined_wav),
            "-map_metadata",
            "-1",
            "-c:a",
            "libmp3lame",
            "-b:a",
            "128k",
            "-ar",
            str(CONFIG["sample_rate"]),
            "-ac",
            "1",
            str(output),
        ]
    )
    if not output.exists() or output.stat().st_size < 1024:
        raise RuntimeError("joined MP3 missing or too small")
    return duration_seconds(output)


async def main() -> int:
    source = json.loads(SOURCE.read_text(encoding="utf-8"))
    grouped = {}
    for item in source:
        grouped.setdefault(item["word"], []).append(item)

    failures = []
    final_lines = []
    word_results = []
    WORK.mkdir(exist_ok=True)

    for word, items in grouped.items():
        print(f"[{word}] synthesizing {len(items)} lines", flush=True)
        word_dir = ROOT / word
        prepared = []

        for index, item in enumerate(items, start=1):
            if item["word"].lower() not in item["line"].lower():
                failures.append(
                    {
                        "word": word,
                        "style": item["style"],
                        "stage": "validation",
                        "reason": "target word missing from line",
                    }
                )
                final_lines.append(
                    {
                        **item,
                        "segment_path": None,
                        "loop_path": None,
                    }
                )
                continue

            try:
                segment = await synthesize_line(item, word_dir, index)
                prepared.append((index, item, segment))
                print(
                    f"  {index:02d}/{len(items)} {item['style']}: "
                    f"{item['character']} -> {CONFIG['voice_map'][item['character']]['voice_id']}",
                    flush=True,
                )
            except Exception as exc:
                failures.append(
                    {
                        "word": word,
                        "style": item["style"],
                        "stage": "tts",
                        "reason": str(exc),
                    }
                )
                prepared.append((index, item, None))
                print(f"  {index:02d}/{len(items)} {item['style']}: FAILED", flush=True)

        loop_file = word_dir / f"{word}_loop.mp3"
        loop_duration = None
        loop_path = None
        expected_segments = [
            segment
            for _, _, segment in prepared
            if segment is not None and segment.exists() and segment.stat().st_size > 0
        ]

        if len(prepared) != 5 or len(expected_segments) != 5:
            failures.append(
                {
                    "word": word,
                    "style": None,
                    "stage": "concat",
                    "reason": f"need 5 non-empty segments, found {len(expected_segments)}",
                }
            )
        else:
            try:
                loop_duration = concat_word(word, expected_segments, loop_file)
                loop_path = rel(loop_file)
                word_results.append(
                    {
                        "word": word,
                        "loop_path": loop_path,
                        "duration_seconds": loop_duration,
                        "segment_count": 5,
                        "silence_seconds_between_segments": CONFIG["silence_seconds"],
                        "loop_mode": "player_loop_required",
                    }
                )
                print(f"[{word}] loop -> {loop_path} ({loop_duration}s)", flush=True)
            except Exception as exc:
                failures.append(
                    {
                        "word": word,
                        "style": None,
                        "stage": "concat",
                        "reason": str(exc),
                    }
                )
                print(f"[{word}] concat FAILED", flush=True)

        for index, item, segment in prepared:
            final_lines.append(
                {
                    **item,
                    "segment_path": rel(segment) if segment is not None else None,
                    "loop_path": loop_path,
                }
            )

    (ROOT / "lines.json").write_text(
        json.dumps(final_lines, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    report = {
        "engine": CONFIG["engine"],
        "engine_version": CONFIG["engine_version"],
        "engine_note": CONFIG["engine_note"],
        "generated_at": datetime.now().astimezone().isoformat(timespec="seconds"),
        "word_count": len(grouped),
        "line_count": len(source),
        "successful_segments": sum(
            1 for line in final_lines if line["segment_path"] is not None
        ),
        "successful_loops": len(word_results),
        "loop_playback_note": "MP3 has no native loop flag; enable loop/repeat mode in the player.",
        "words": word_results,
        "voice_map": CONFIG["voice_map"],
        "failures": failures,
    }
    (ROOT / "build_report.json").write_text(
        json.dumps(report, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    write_gui_data(ROOT, final_lines, report)

    shutil.rmtree(WORK, ignore_errors=True)
    print(
        f"done: {report['successful_segments']}/{len(source)} segments, "
        f"{report['successful_loops']}/{len(grouped)} loops, "
        f"{len(failures)} failures",
        flush=True,
    )
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(asyncio.run(main()))
