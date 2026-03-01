---
name: onnx-asr-transcription
description: Executes high-speed, local Automatic Speech Recognition (ASR) using the pure-Python onnx-asr package. Use for transcribing audio files (.wav, .mp3, .m4a, etc.), generating subtitles with timestamps, or processing speech-to-text locally. Trigger when requested to transcribe audio, especially for privacy-sensitive or edge environments where cloud APIs are not desired.
---

# ONNX-ASR Transcription Skill

## Core Behaviors

Use `onnx-asr` for efficient, hardware-agnostic speech-to-text.

-   **Default Model:** Always use `nemo-parakeet-tdt-0.6b-v2` for English transcription unless otherwise specified.
-   **Audio Validation:** Verify audio is 16kHz mono `.wav`. If not, use `ffmpeg` to convert it:
    ```bash
    ffmpeg -i input_file -ar 16000 -ac 1 converted_audio.wav
    ```
-   **Duration Check:**
    -   **Under 20 seconds:** Use the CLI: `onnx-asr nemo-parakeet-tdt-0.6b-v2 audio.wav`
    -   **Over 20 seconds:** Use the bundled VAD script to prevent hallucinations: `python skills/onnx-asr/scripts/transcribe_long.py audio.wav`
-   **Timestamp Extraction:** Use the bundled script for subtitle or JSON metadata tasks: `python skills/onnx-asr/scripts/extract_timestamps.py audio.wav`

## Self-Healing Protocols

-   **Symlink Bug:** If you see `FAIL : External data path validation failed`, upgrade `onnxruntime` immediately:
    ```bash
    pip install "onnxruntime>=1.24.2"
    ```
-   **Dependencies:** If `onnx-asr` is missing, install it:
    ```bash
    pip install "onnx-asr[cpu,hub]"
    ```
-   **Memory:** Ensure ~2.5GB RAM is available for the Parakeet model. Avoid concurrent model instantiations.

## Reference Materials

-   **Benchmarking & Accuracy:** See [references/benchmarks.md](references/benchmarks.md) for Word Error Rate (WER) and Real-Time Factor (RTFx) data comparing Parakeet-TDT to Whisper.
-   **Architecture Details:** See [references/architecture.md](references/architecture.md) for information on the Token-and-Duration Transducer (TDT) and ONNX integration.
