window.DEMO_DATA = {
  "lines": [
    {
      "word": "dream",
      "style": "noir",
      "line": "The city sells you a dream, then sends you the bill with the rain. I stopped buying years ago.",
      "character": "noir_detective",
      "emotion": "weary",
      "segment_path": "dream/segments/01_noir.mp3",
      "loop_path": "dream/dream_loop.mp3"
    },
    {
      "word": "dream",
      "style": "rom-com",
      "line": "I had this ridiculous dream where we got married in a laundromat, and honestly, I woke up smiling.",
      "character": "romcom_lead",
      "emotion": "playful",
      "segment_path": "dream/segments/02_rom-com.mp3",
      "loop_path": "dream/dream_loop.mp3"
    },
    {
      "word": "dream",
      "style": "sci-fi",
      "line": "In the archive, a dream is only a memory the machine has not deleted yet.",
      "character": "scifi_ai",
      "emotion": "detached",
      "segment_path": "dream/segments/03_sci-fi.mp3",
      "loop_path": "dream/dream_loop.mp3"
    },
    {
      "word": "dream",
      "style": "thriller",
      "line": "You think you can wake up and walk away? This dream belongs to me now.",
      "character": "thriller_villain",
      "emotion": "menacing",
      "segment_path": "dream/segments/04_thriller.mp3",
      "loop_path": "dream/dream_loop.mp3"
    },
    {
      "word": "dream",
      "style": "period",
      "line": "She carried her dream through the long winter, folded neatly beneath her coat.",
      "character": "period_narrator",
      "emotion": "wistful",
      "segment_path": "dream/segments/05_period.mp3",
      "loop_path": "dream/dream_loop.mp3"
    },
    {
      "word": "light",
      "style": "noir",
      "line": "The neon light lied to me, same as the dame beside it. I followed anyway.",
      "character": "noir_detective",
      "emotion": "wry",
      "segment_path": "light/segments/01_noir.mp3",
      "loop_path": "light/light_loop.mp3"
    },
    {
      "word": "light",
      "style": "rom-com",
      "line": "You are the only person who makes the morning light feel like a plot twist I actually want.",
      "character": "romcom_lead",
      "emotion": "flirty",
      "segment_path": "light/segments/02_rom-com.mp3",
      "loop_path": "light/light_loop.mp3"
    },
    {
      "word": "light",
      "style": "sci-fi",
      "line": "The ship's last light is fading. Our oxygen is not far behind.",
      "character": "scifi_ai",
      "emotion": "ominous",
      "segment_path": "light/segments/03_sci-fi.mp3",
      "loop_path": "light/light_loop.mp3"
    },
    {
      "word": "light",
      "style": "thriller",
      "line": "Keep the light off. If they see you, I will have to finish what they started.",
      "character": "thriller_villain",
      "emotion": "threatening",
      "segment_path": "light/segments/04_thriller.mp3",
      "loop_path": "light/light_loop.mp3"
    },
    {
      "word": "light",
      "style": "period",
      "line": "At dawn, the light crept across the ballroom floor like a servant who knew too much.",
      "character": "period_narrator",
      "emotion": "reflective",
      "segment_path": "light/segments/05_period.mp3",
      "loop_path": "light/light_loop.mp3"
    },
    {
      "word": "night",
      "style": "noir",
      "line": "It was the kind of night where every alley keeps a secret, and none of them are yours.",
      "character": "noir_detective",
      "emotion": "weary",
      "segment_path": "night/segments/01_noir.mp3",
      "loop_path": "night/night_loop.mp3"
    },
    {
      "word": "night",
      "style": "rom-com",
      "line": "If tonight goes badly, at least the night sky still looks fantastic over this terrible karaoke bar.",
      "character": "romcom_lead",
      "emotion": "playful",
      "segment_path": "night/segments/02_rom-com.mp3",
      "loop_path": "night/night_loop.mp3"
    },
    {
      "word": "night",
      "style": "sci-fi",
      "line": "Night cycle initiated. All human crew are advised to remain asleep until further notice.",
      "character": "scifi_ai",
      "emotion": "clinical",
      "segment_path": "night/segments/03_sci-fi.mp3",
      "loop_path": "night/night_loop.mp3"
    },
    {
      "word": "night",
      "style": "thriller",
      "line": "One more night, and the whole city will forget your name, if I let it.",
      "character": "thriller_villain",
      "emotion": "ominous",
      "segment_path": "night/segments/04_thriller.mp3",
      "loop_path": "night/night_loop.mp3"
    },
    {
      "word": "night",
      "style": "period",
      "line": "The night was long, the candles were short, and the heart was shorter still.",
      "character": "period_narrator",
      "emotion": "melancholic",
      "segment_path": "night/segments/05_period.mp3",
      "loop_path": "night/night_loop.mp3"
    }
  ],
  "report": {
    "engine": "edge-tts",
    "engine_version": "7.4.2",
    "engine_note": "No TTS MCP tool was exposed in the session. This demo uses verified Edge TTS voice IDs. Emotion is realized through the prosody map because Edge TTS does not expose a native emotion/style parameter.",
    "generated_at": "2026-12-07T17:24:08+08:00",
    "word_count": 3,
    "line_count": 15,
    "successful_segments": 15,
    "successful_loops": 3,
    "loop_playback_note": "MP3 has no native loop flag; enable loop/repeat mode in the player.",
    "words": [
      {
        "word": "dream",
        "loop_path": "dream/dream_loop.mp3",
        "duration_seconds": 32.96,
        "segment_count": 5,
        "silence_seconds_between_segments": 0.5,
        "loop_mode": "player_loop_required"
      },
      {
        "word": "light",
        "loop_path": "light/light_loop.mp3",
        "duration_seconds": 32.6,
        "segment_count": 5,
        "silence_seconds_between_segments": 0.5,
        "loop_mode": "player_loop_required"
      },
      {
        "word": "night",
        "loop_path": "night/night_loop.mp3",
        "duration_seconds": 32.216,
        "segment_count": 5,
        "silence_seconds_between_segments": 0.5,
        "loop_mode": "player_loop_required"
      }
    ],
    "voice_map": {
      "noir_detective": {
        "voice_id": "en-US-GuyNeural",
        "profile": "low, gritty male"
      },
      "romcom_lead": {
        "voice_id": "en-US-AriaNeural",
        "profile": "bright, upbeat female"
      },
      "scifi_ai": {
        "voice_id": "en-US-SteffanNeural",
        "profile": "calm, neutral synthetic"
      },
      "thriller_villain": {
        "voice_id": "en-US-ChristopherNeural",
        "profile": "deep, oppressive male"
      },
      "period_narrator": {
        "voice_id": "en-GB-ThomasNeural",
        "profile": "measured, elegant British narrator"
      }
    },
    "failures": []
  }
};
