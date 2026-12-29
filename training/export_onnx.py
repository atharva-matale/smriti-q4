"""Export training/smriti-1-hf/ to 4-bit ONNX for Transformers.js / WebGPU."""

import subprocess
import sys
from pathlib import Path

TRAINING_DIR = Path(__file__).parent
HF_DIR = TRAINING_DIR / "smriti-1-hf"
ONNX_DIR = TRAINING_DIR / "smriti-1-onnx"


def main() -> None:
    if not HF_DIR.exists():
        raise FileNotFoundError(f"Merged HF model not found at {HF_DIR}")

    ONNX_DIR.mkdir(parents=True, exist_ok=True)
    cmd = [
        sys.executable,
        "-m",
        "optimum.exporters.onnx",
        "--model",
        str(HF_DIR),
        "--task",
        "text-generation-with-past",
        str(ONNX_DIR),
    ]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)
    print(f"Exported ONNX model to {ONNX_DIR}")


if __name__ == "__main__":
    main()
