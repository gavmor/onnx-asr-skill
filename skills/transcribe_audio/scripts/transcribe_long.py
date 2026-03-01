import argparse
import onnx_asr
import os

def main():
    parser = argparse.ArgumentParser(description="Transcribe long-form audio using onnx-asr with VAD.")
    parser.add_argument("audio_path", help="Path to the .wav file (16kHz mono)")
    parser.add_argument("--model", default="nemo-parakeet-tdt-0.6b-v2", help="Model name")
    parser.add_argument("--output", default="transcript.txt", help="Output transcript file")
    args = parser.parse_args()

    if not os.path.exists(args.audio_path):
        print(f"Error: {args.audio_path} not found.")
        return

    print(f"Loading model: {args.model}")
    model = onnx_asr.load_model(args.model)
    
    print("Loading Silero VAD...")
    vad = onnx_asr.load_vad("silero")
    model.with_vad(vad)

    print(f"Transcribing {args.audio_path}...")
    results = model.recognize(args.audio_path)

    full_transcript = []
    for res in results:
        # print(res.text)
        full_transcript.append(res.text)

    with open(args.output, "w") as f:
        f.write(" ".join(full_transcript))
    
    print(f"Transcription complete. Saved to {args.output}")

if __name__ == "__main__":
    main()
