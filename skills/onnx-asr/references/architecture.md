# ASR Architecture & TDT

The `onnx-asr` skill utilizes modern speech-to-text architectures to provide high-performance transcription at the edge.

## Token-and-Duration Transducer (TDT)

The Parakeet-TDT model (Token-and-Duration Transducer) is a breakthrough in ASR decoding. Unlike standard Auto-Regressive (AR) decoders which generate tokens sequentially, TDT:
1.  **Concurrent Prediction:** Simultaneously predicts both the semantic token and its acoustic duration.
2.  **Latency:** Dramatically reduces inference latency while maintaining accuracy compared to CTC or RNN-T models.
3.  **Synchronization:** Provides high-fidelity timestamp metadata natively due to the duration prediction.

## ONNX Runtime (ORT)

The package relies on the Open Neural Network Exchange (ONNX) format, which offers:
-   **Hardware Agnosticism:** Runs on CPU and GPU across Linux, macOS, and Windows.
-   **Execution Providers:** Supports CUDA, TensorRT, CoreML, ROCm, and DirectML.
-   **Pure-Python Dependency:** Bypasses heavy frameworks like PyTorch and FFmpeg for the inference engine itself.

## Audio Preprocessing

`onnx-asr` implements its own:
-   **Mel-Spectrogram Generation:** Converts raw audio vectors to log-mel spectrograms.
-   **Greedy Search Decoders:** Efficiently decodes the model output into text.
-   **Voice Activity Detection (VAD):** Integrates Silero VAD for intelligent audio chunking.
