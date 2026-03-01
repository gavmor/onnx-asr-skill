import argparse
import onnx_asr
import json
import os

def main():
    parser = argparse.ArgumentParser(description="Extract timestamps from audio using onnx-asr.")
    parser.add_argument("audio_path", help="Path to the .wav file (16kHz mono)")
    parser.add_argument("--model", default="nemo-parakeet-tdt-0.6b-v2", help="Model name")
    parser.add_argument("--output", default="timestamps.json", help="Output JSON file")
    args = parser.parse_args()

    if not os.path.exists(args.audio_path):
        print(f"Error: {args.audio_path} not found.")
        return

    print(f"Loading model: {args.model}")
    model = onnx_asr.load_model(args.model)
    
    print(f"Transcribing {args.audio_path}...")
    result = model.recognize(args.audio_path)

    timestamp_data = []
    for token in result.tokens:
        timestamp_data.append({
            "text": token.text,
            "start": round(token.start_time, 2),
            "end": round(token.end_time, 2)
        })

    with open(args.output, "w") as f:
        json.dump(timestamp_data, f, indent=4)
    
    print(f"Timestamps saved to {args.output}")

if __name__ == "__main__":
    main()
