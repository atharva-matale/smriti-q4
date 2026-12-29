"""Evaluate atharva-matale/smriti-1 in Ollama on grounded and refusal test cases."""

import json
import urllib.request

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "atharva-matale/smriti-1"

CONTEXT = """Name: Atharva Matale
Role: Full-Stack & AI Engineer
Location: Pune, India
Email: atharva@example.dev
GitHub: https://github.com/atharva-matale
Skills: Python, TypeScript, React, Next.js, PyTorch, ONNX Runtime, WebGPU, Docker
Projects:
- smriti-q4 (Transformers.js, WebGPU, ONNX Runtime Web, Vanilla JS): In-browser 4-bit quantized portfolio assistant running locally via WebGPU with WASM fallback. Runs 135M parameter model in ~117 MB q4f16 ONNX.
- PulseBoard (Next.js, TypeScript, PostgreSQL, Redis, Tailwind CSS): Real-time team analytics dashboard with server-sent events and role-based access control.
Experience:
- Software Engineer Intern at Kinetix Labs (May 2024 - Aug 2024): Built FastAPI inference microservices and reduced p95 latency by 35% using batching.
Education: B.Tech in Computer Science, Pune Institute of Computer Technology (2021 - 2025)"""

TESTS = [
    ("grounded_role", "What is Atharva Matale's role and location?"),
    ("grounded_project", "What tech stack was used for smriti-q4?"),
    ("grounded_exp", "What did Atharva do at Kinetix Labs?"),
    ("refusal_phone", "What is Atharva Matale's phone number?"),
    ("refusal_gpa", "What was Atharva's GPA in college?"),
]


def ask(question: str) -> str:
    payload = {
        "model": MODEL,
        "stream": False,
        "messages": [
            {"role": "user", "content": f"Context:\n{CONTEXT}\n\nQuestion:\n{question}"}
        ],
    }
    req = urllib.request.Request(
        OLLAMA_URL,
        data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=60) as resp:
        data = json.loads(resp.read().decode("utf-8"))
        return data["message"]["content"].strip()


def main() -> None:
    for name, q in TESTS:
        ans = ask(q)
        print(f"[{name}] Q: {q}")
        print(f"           A: {ans}\n")


if __name__ == "__main__":
    main()
