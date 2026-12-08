import json
from pathlib import Path


def write_gui_data(root: Path, lines=None, report=None) -> Path:
    root = Path(root)
    if lines is None:
        lines = json.loads((root / "lines.json").read_text(encoding="utf-8"))
    if report is None:
        report = json.loads((root / "build_report.json").read_text(encoding="utf-8"))

    payload = {"lines": lines, "report": report}
    target = root / "lines.js"
    target.write_text(
        "window.DEMO_DATA = "
        + json.dumps(payload, ensure_ascii=False, indent=2)
        + ";\n",
        encoding="utf-8",
    )
    return target


if __name__ == "__main__":
    output = write_gui_data(Path(__file__).resolve().parent)
    print(f"GUI data written: {output}")
