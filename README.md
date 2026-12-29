# smriti-1: Local Portfolio RAG Assistant (WebGPU & Ollama)

`smriti-1` is a 135M-parameter language model fine-tuned from `HuggingFaceTB/SmolLM2-135M-Instruct` for grounded developer portfolio Q&A. It runs locally in two formats:

- **In the browser** using `@huggingface/transformers` v3 and 4-bit ONNX (`WebGPU` with automatic `WASM` CPU fallback).
- **Locally via Ollama** as [`atharva-matale/smriti-1`](https://ollama.com/atharva-matale/smriti-1) (`Q4_K_M` GGUF, ~100.6 MiB).

No backend servers or paid API keys are required.

---

## Ollama Usage

```bash
ollama run atharva-matale/smriti-1
```

Sample prompt:

```text
Context:
Name: Atharva Matale
Role: Full-Stack & AI Engineer
Location: Pune, India
Skills: Python, TypeScript, React, Next.js, PyTorch, ONNX Runtime, WebGPU, Docker
Projects:
- smriti-1 (Transformers.js, WebGPU, ONNX Runtime Web): In-browser 4-bit quantized portfolio assistant running locally via WebGPU with WASM fallback.

Question:
What tech stack was used for smriti-1?
```

If a question asks for details missing from `Context:`, the model is trained to refuse rather than guess.

---

## Repository Structure

```text
├── models/
│   └── smriti-1/                  # Local 4-bit ONNX model files (gitignored)
│       ├── config.json
│       ├── generation_config.json
│       ├── tokenizer.json
│       ├── tokenizer_config.json
│       └── onnx/
│           └── model_q4.onnx
├── training/
│   ├── generate_dataset.py        # Builds smriti_dataset.jsonl (ChatML format)
│   ├── smriti_dataset.jsonl       # 344 portfolio RAG Q&A examples (23.3% refusals)
│   ├── train_smriti.py            # LoRA fine-tuning on SmolLM2-135M-Instruct
│   ├── export_onnx.py             # Exports merged HF model to ONNX
│   ├── Modelfile                  # Ollama Modelfile (ChatML template, Q4_K_M)
│   ├── eval_ollama.py             # 5-case grounded + refusal evaluation script
│   └── OLLAMA_DESCRIPTION.md      # Description for the Ollama model page
├── profile-knowledge.js           # Structured resume & knowledge base template
├── ai-worker.js                   # Web Worker: model loader, memory, and guardrails
├── portfolio-ai-client.js         # Frontend helper with 2.5s background preload
├── test.html                      # Interactive local test console
├── build_custom_model.py          # Legacy download/patch helper
├── TUNING_GUIDE.md                # Guide to customizing profile-knowledge.js
└── README.md
```

---

## Quick Start (Browser Test Console)

1. Serve the repository over HTTP (Web Workers and WASM require HTTP/HTTPS):

   ```bash
   python -m http.server 8080
   ```

2. Open `http://localhost:8080/test.html` in your browser and click **Download & Load Model**.

For production deployments, set `env.allowRemoteModels = true` in `ai-worker.js` and point `MODEL_ID` to your hosted Hugging Face model repo ID.

---

## Embedding Into Your Site

```javascript
import { askPortfolioAI } from './portfolio-ai-client.js';

askPortfolioAI(
  "What projects have you built?",
  (token) => {
    chatBubble.textContent += token;
  },
  (fullReply) => {
    console.log("Response finished:", fullReply);
  }
);
```

---

## Training & Export Pipeline

1. Generate the dataset:
   ```bash
   python training/generate_dataset.py
   ```
2. Fine-tune and merge LoRA weights into `training/smriti-1-hf/`:
   ```bash
   python training/train_smriti.py
   ```
3. Export to ONNX (`training/smriti-1-onnx/`):
   ```bash
   python training/export_onnx.py
   ```
4. Quantize to `Q4_K_M` GGUF with `llama.cpp`, then register and test in Ollama:
   ```bash
   cd training
   ollama create atharva-matale/smriti-1 -f ./Modelfile
   python ./eval_ollama.py
   ollama push atharva-matale/smriti-1
   ```

Large weights and checkpoints (`*.gguf`, `*.onnx`, `*.safetensors`, `training/checkpoints/`, `training/smriti-1-hf/`, `training/smriti-1-onnx/`, `models/smriti-1/`) are excluded in `.gitignore`.

---

## Known Limitations

- At 135M parameters, `smriti-1` is built for short, focused context windows and simple RAG lookups.
- It is not a general-purpose coding or reasoning model.
- On small fine-tuning datasets, retrieval accuracy and strict refusal behavior can still drift on unfamiliar phrasings.

## License

MIT License. Fine-tuned from `HuggingFaceTB/SmolLM2-135M-Instruct`.

## Credits

Built and maintained by **Atharva Matale**.

- **Ollama**: https://ollama.com/atharva-matale/smriti-1
- **GitHub**: https://github.com/atharva-matale
- **LinkedIn**: https://www.linkedin.com/in/atharvamatale/
