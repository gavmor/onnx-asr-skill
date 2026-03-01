---
name: transcribe_audio
description: Executes high-speed, local Automatic Speech Recognition (ASR) using the pure-Python onnx-asr package. Use for transcribing audio files (.wav, .mp3, .m4a, etc.), generating subtitles with timestamps, or processing speech-to-text locally. Trigger when requested to transcribe audio, especially for privacy-sensitive or edge environments where cloud APIs are not desired.
---

# ONNX-ASR Transcription Skill

This skill provides practical, local speech-to-text capabilities using `onnx-asr`. 

## 🎯 Menu of Models & Use Cases

Choose the right model based on the use case. By default, use `nemo-parakeet-tdt-0.6b-v2` for general English.

| Model | Best For | Characteristics |
| :--- | :--- | :--- |
| `nemo-parakeet-tdt-0.6b-v2` | General purpose English | High accuracy, fast, requires ~2.5GB RAM |
| `nemo-canary-1b-v1` | Multi-lingual & Translation | Supports English, Spanish, German, French. Slower, higher RAM. |
| `whisper-base.en` | Low resource English | Very fast, lower accuracy, ~500MB RAM |
| `whisper-small` | Low resource Multi-lingual | Balanced speed/accuracy for multiple languages, ~1GB RAM |

## 🚀 Practical Examples

### 1. Quick CLI Transcription (Under 20 seconds)
Use the CLI for short audio snippets.
```bash
onnx-asr nemo-parakeet-tdt-0.6b-v2 audio.wav
```

### 2. Long Audio Transcription (Over 20 seconds)
Long files need Voice Activity Detection (VAD) to prevent hallucinations. Use the bundled script:
```bash
python skills/transcribe_audio/scripts/transcribe_long.py meeting_recording.wav
```

### 3. Extracting Timestamps / Subtitles
To get word-level timestamps or generate JSON metadata:
```bash
python skills/transcribe_audio/scripts/extract_timestamps.py interview.wav
```

### 4. Python API: Basic Transcription
For integration into other Python scripts:
```python
import librosa
from onnx_asr import ASRPipeline

# Load model
asr = ASRPipeline("nemo-parakeet-tdt-0.6b-v2")

# Load audio (must be 16kHz mono)
audio, sr = librosa.load("audio.wav", sr=16000, mono=True)

# Transcribe
text = asr.transcribe(audio)
print(text)
```

## 🛠️ Audio Pre-processing

`onnx-asr` models typically expect 16kHz mono `.wav` files. Always convert the user's audio first if you aren't sure of its format:

```bash
ffmpeg -i input_file.mp3 -ar 16000 -ac 1 converted_audio.wav
```

## 🩹 Self-Healing & Troubleshooting

-   **Installation:** If `onnx-asr` is missing: `uv tool install "onnx-asr[gpu,hub]"`
-   **Symlink/External Data Error:** If you see `FAIL : External data path validation failed`, upgrade onnxruntime: `uv tool upgrade "onnxruntime>=1.24.2"`
-   **Memory Errors:** Ensure the host has enough RAM for the chosen model. Avoid instantiating multiple models concurrently.