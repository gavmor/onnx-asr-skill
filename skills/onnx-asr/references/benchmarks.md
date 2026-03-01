# ASR Benchmarking & Accuracy

Empirical analysis indicates that `nvidia/nemo-parakeet-tdt-0.6b-v2` is the optimal default for English transcription.

## Accuracy Metrics (Word Error Rate - WER)

| Model Architecture | Package | Character Error Rate (CER) | Word Error Rate (WER) |
| :--- | :--- | :--- | :--- |
| **Nemo Parakeet TDT 0.6B V2** | **onnx-asr** | **3.88%** | **6.52%** |
| Nemo Parakeet RNN-T 0.6B | onnx-asr | 3.64% | 6.33% |
| Whisper Base | onnx-asr | 7.52% | 12.76% |
| Whisper Base | default | 7.81% | 13.24% |

## Inference Speed (Real-Time Factor - RTFx)

RTFx denotes how many seconds of audio can be processed per second of compute time.

| Model Size / Architecture | Framework | Specific Model Name | Inference Time (Ryzen 5 5600X) |
| :--- | :--- | :--- | :--- |
| **Parakeet-TDT XL** | **onnx-asr** | **nemo-parakeet-tdt-0.6b-v2** | **0.26s** |
| Whisper Tiny | onnx-asr | whisper-tiny.en | 0.35s |
| Whisper Base | onnx-asr | whisper-base | 0.60s |
| Whisper Large | onnx-asr | whisper-large-v3-turbo | 8.10s |

*Data based on short voice commands (e.g., "Turn on the living room lamp").*
