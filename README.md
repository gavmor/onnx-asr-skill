# onnx-asr Agentic Skill

This repository contains the `onnx-asr-transcription` agentic skill, designed for high-speed, local Automatic Speech Recognition (ASR) using the `onnx-asr` package.

## Features
- **Pure-Python & ONNX:** Bypasses heavy frameworks like PyTorch and FFmpeg.
- **Optimized for Edge:** Defaults to the efficient `nemo-parakeet-tdt-0.6b-v2` model.
- **Long-Form Transcription:** Includes Voice Activity Detection (VAD) for transcribing long audio files.
- **Timestamp Extraction:** Built-in scripts for generating precise metadata and subtitles.
- **Self-Healing:** Built-in protocols for resolving common environment issues.

## Skill Structure
```text
skills/onnx-asr/
├── SKILL.md                 # Primary agent instructions
├── references/              # Detailed performance and architectural docs
│   ├── benchmarks.md
│   └── architecture.md
└── scripts/                 # Reusable Python scripts
    ├── transcribe_long.py
    └── extract_timestamps.py
```

## Requirements
- `onnx-asr`
- `ffmpeg` (for format conversion)

## License
MIT
