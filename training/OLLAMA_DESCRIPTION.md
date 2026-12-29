# smriti-1

`smriti-1` is a 135M-parameter language model fine-tuned from `HuggingFaceTB/SmolLM2-135M-Instruct` for grounded developer portfolio Q&A. It is designed for retrieval-augmented generation (RAG) where a short portfolio context is passed in the prompt and the model must answer strictly from that context.

## Model Details

- **Base model**: `HuggingFaceTB/SmolLM2-135M-Instruct`
- **Quantization**: `Q4_K_M` (~105 MB GGUF)
- **Context window**: `4096` tokens
- **Training objective**: Grounded portfolio RAG Q&A with explicit refusal when requested details are missing from `Context:`

## Usage

Run the model locally with Ollama:

```bash
ollama run atharva-matale/smriti-1
```

### Sample Prompt

```text
Context:
Name: Atharva Matale
Role: Full-Stack & AI Engineer
Location: Pune, India
Skills: Python, TypeScript, React, Next.js, PyTorch, ONNX Runtime, WebGPU, Docker
Projects:
- smriti-q4 (Transformers.js, WebGPU, ONNX Runtime Web): In-browser 4-bit quantized portfolio assistant running locally via WebGPU with WASM fallback.

Question:
What tech stack was used for smriti-q4?
```

If you ask a question whose answer is not in `Context:` (for example, a phone number or GPA that was not provided), `smriti-1` is trained to state that the information is not in the provided context instead of guessing.

## Known Limitations

- At 135M parameters, `smriti-1` is built for short, focused context windows and single-turn or short multi-turn RAG lookups.
- It is not a general-purpose coding or reasoning model.
- Long, noisy contexts or complex multi-hop questions may reduce answer accuracy.
