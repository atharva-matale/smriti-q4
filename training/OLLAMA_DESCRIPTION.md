# smriti-1

`smriti-1` is a 135M-parameter language model fine-tuned from `HuggingFaceTB/SmolLM2-135M-Instruct` for grounded developer portfolio Q&A. It is built for retrieval-augmented generation (RAG) where a short portfolio context is passed in the prompt and the model must answer strictly from that context.

## Model Details

- **Base model**: `HuggingFaceTB/SmolLM2-135M-Instruct`
- **Quantization**: `Q4_K_M` (~100.6 MiB GGUF)
- **Context window**: `4096` tokens
- **Training objective**: Grounded portfolio RAG Q&A with explicit refusal when requested details are missing from `Context:`
- **Source & WebGPU app**: https://github.com/atharva-matale/smriti-q4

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
- smriti-1 (Transformers.js, WebGPU, ONNX Runtime Web): In-browser 4-bit quantized portfolio assistant running locally via WebGPU with WASM fallback.

Question:
What tech stack was used for smriti-1?
```

If a question asks for details missing from `Context:` (for example, a phone number or GPA that was not provided), `smriti-1` is trained to state that the information is not in the provided context instead of guessing.

## Known Limitations

- At 135M parameters, `smriti-1` is built for short, focused context windows and simple RAG lookups.
- It is not a general-purpose coding or reasoning model.
- Long, noisy contexts or complex multi-hop questions may reduce answer accuracy.

## Credits

Built and maintained by **Atharva Matale**.

- **GitHub**: https://github.com/atharva-matale
- **LinkedIn**: https://www.linkedin.com/in/atharvamatale/
- **Repository**: https://github.com/atharva-matale/smriti-q4
