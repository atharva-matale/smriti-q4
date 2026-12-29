"""Export training/smriti-1-hf/ to 4-bit ONNX for Transformers.js / WebGPU."""

import shutil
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
    for fname in ("tokenizer.json", "tokenizer_config.json", "chat_template.jinja"):
        src_file = HF_DIR / fname
        if src_file.exists():
            shutil.copy2(src_file, ONNX_DIR / fname)
    print(f"Exported ONNX model and tokenizer files to {ONNX_DIR}")


if __name__ == "__main__":
    main()
