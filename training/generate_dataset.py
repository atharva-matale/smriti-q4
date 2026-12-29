"""Generate a grounded developer-portfolio RAG Q&A dataset in ChatML format."""

import json
import random
from pathlib import Path

SYSTEM_PROMPT = (
    "You are smriti-1, a grounded developer portfolio assistant. "
    "Answer the user's question using only the provided Context. "
    "If the answer is not in the Context, clearly state that you do not have that information."
)

PROFILES = [
    {
        "name": "Atharva Matale",
        "role": "Full-Stack & AI Engineer",
        "location": "Pune, India",
        "email": "atharva@example.dev",
        "github": "https://github.com/atharva-matale",
        "skills": ["Python", "TypeScript", "React", "Next.js", "PyTorch", "ONNX Runtime", "WebGPU", "Docker"],
        "projects": [
            {
                "name": "smriti-q4",
                "stack": "Transformers.js, WebGPU, ONNX Runtime Web, Vanilla JS",
                "summary": "In-browser 4-bit quantized portfolio assistant running locally via WebGPU with WASM fallback.",
                "metric": "Runs 135M parameter model in ~117 MB q4f16 ONNX.",
            },
            {
                "name": "PulseBoard",
                "stack": "Next.js, TypeScript, PostgreSQL, Redis, Tailwind CSS",
                "summary": "Real-time team analytics dashboard with server-sent events and role-based access control.",
                "metric": "Handled 10k concurrent SSE connections in load testing.",
            },
        ],
        "experience": [
            {
                "company": "Kinetix Labs",
                "title": "Software Engineer Intern",
                "period": "May 2024 - Aug 2024",
                "work": "Built FastAPI inference microservices and reduced p95 latency by 35% using batching.",
            }
        ],
        "education": "B.Tech in Computer Science, Pune Institute of Computer Technology (2021 - 2025)",
    },
    {
        "name": "Riya Deshmukh",
        "role": "Backend & Distributed Systems Engineer",
        "location": "Bengaluru, India",
        "email": "riya.d@example.dev",
        "github": "https://github.com/riyadeshmukh",
        "skills": ["Go", "Rust", "Kubernetes", "gRPC", "Kafka", "PostgreSQL", "Prometheus"],
        "projects": [
            {
                "name": "LogStream",
                "stack": "Go, Kafka, ClickHouse, Docker",
                "summary": "High-throughput log ingestion pipeline with structured JSON parsing and retention policies.",
                "metric": "Ingested 50,000 events/sec on a 3-node cluster.",
            },
            {
                "name": "KVStore-RS",
                "stack": "Rust, Tokio, Raft",
                "summary": "Distributed key-value store implementing Raft consensus for leader election and log replication.",
                "metric": "Passed Jepsen-style partition recovery tests.",
            },
        ],
        "experience": [
            {
                "company": "CloudScale Systems",
                "title": "Backend Engineer",
                "period": "Jul 2023 - Present",
                "work": "Designed gRPC billing services and migrated monolith endpoints to Go microservices.",
            }
        ],
        "education": "B.E. in Information Technology, RV College of Engineering (2019 - 2023)",
    },
    {
        "name": "Kabir Nair",
        "role": "Frontend & Design Systems Engineer",
        "location": "Mumbai, India",
        "email": "kabir@example.dev",
        "github": "https://github.com/kabirnair",
        "skills": ["TypeScript", "React", "Vue 3", "CSS", "Playwright", "Storybook", "Vite"],
        "projects": [
            {
                "name": "AetherUI",
                "stack": "React, TypeScript, Radix Primitives, Storybook",
                "summary": "Accessible component library with 32 WCAG AA compliant primitives and keyboard navigation.",
                "metric": "Adopted across 4 internal product teams.",
            },
            {
                "name": "CanvasFlow",
                "stack": "TypeScript, HTML5 Canvas, Web Workers",
                "summary": "Node-based diagramming tool with off-main-thread layout computation.",
                "metric": "Maintains 60fps with 1,500+ nodes.",
            },
        ],
        "experience": [
            {
                "company": "PixelCraft Studio",
                "title": "Frontend Developer",
                "period": "Jan 2023 - Present",
                "work": "Led design system migration to TypeScript and cut bundle size by 28%.",
            }
        ],
        "education": "B.Sc. in Computer Science, University of Mumbai (2019 - 2022)",
    },
    {
        "name": "Elena Rostova",
        "role": "MLOps & Applied AI Engineer",
        "location": "Berlin, Germany",
        "email": "elena.rostova@example.dev",
        "github": "https://github.com/erostova",
        "skills": ["Python", "PyTorch", "vLLM", "Triton", "Kubernetes", "Terraform", "AWS"],
        "projects": [
            {
                "name": "EvalGate",
                "stack": "Python, FastAPI, SQLite, Pytest",
                "summary": "Automated LLM regression harness that scores groundedness and latency on every PR.",
                "metric": "Caught 14 prompt regressions before production deploy.",
            },
            {
                "name": "QuantBench",
                "stack": "Python, llama.cpp, ONNX Runtime",
                "summary": "Benchmarking suite comparing Q4_K_M GGUF and Q4 ONNX throughput on consumer hardware.",
                "metric": "Profiled 12 models across CPU and WebGPU.",
            },
        ],
        "experience": [
            {
                "company": "NordicAI GmbH",
                "title": "MLOps Engineer",
                "period": "Mar 2022 - Present",
                "work": "Managed GPU inference clusters on EKS and automated model quantization pipelines.",
            }
        ],
        "education": "M.Sc. in Data Science, TU Berlin (2020 - 2022)",
    },
]

REFUSAL_TEMPLATES = [
    "I do not have that information in the provided context.",
    "The provided context does not mention that detail.",
    "I cannot answer that because it is not included in the provided context.",
]

MISSING_QUESTIONS = [
    ("What is {name}'s phone number?", "phone number"),
    ("What is {name}'s current salary or compensation?", "salary"),
    ("Which high school did {name} attend?", "high school"),
    ("Does {name} have any published patents?", "patents"),
    ("What is {name}'s home street address?", "home address"),
    ("Which spoken languages does {name} know?", "spoken languages"),
    ("What was {name}'s GPA in college?", "GPA"),
    ("Is {name} available for relocation to Tokyo?", "relocation"),
    ("What certifications does {name} hold?", "certifications"),
    ("Who is {name}'s current manager?", "manager"),
]


def format_context(p: dict) -> str:
    proj_lines = "\n".join(
        f"- {pr['name']} ({pr['stack']}): {pr['summary']} {pr['metric']}"
        for pr in p["projects"]
    )
    exp_lines = "\n".join(
        f"- {ex['title']} at {ex['company']} ({ex['period']}): {ex['work']}"
        for ex in p["experience"]
    )
    return (
        f"Name: {p['name']}\n"
        f"Role: {p['role']}\n"
        f"Location: {p['location']}\n"
        f"Email: {p['email']}\n"
        f"GitHub: {p['github']}\n"
        f"Skills: {', '.join(p['skills'])}\n"
        f"Projects:\n{proj_lines}\n"
        f"Experience:\n{exp_lines}\n"
        f"Education: {p['education']}"
    )


def build_grounded_examples(p: dict, ctx: str) -> list[dict]:
    qa_pairs = [
        (
            f"What is {p['name']}'s current role and location?",
            f"{p['name']} is a {p['role']} based in {p['location']}.",
        ),
        (
            f"How can I contact {p['name']}?",
            f"You can reach {p['name']} by email at {p['email']} or on GitHub at {p['github']}.",
        ),
        (
            f"What skills does {p['name']} have?",
            f"{p['name']}'s skills include {', '.join(p['skills'])}.",
        ),
        (
            f"Where did {p['name']} study?",
            f"{p['name']} completed {p['education']}.",
        ),
        (
            f"What work experience does {p['name']} have?",
            f"{p['experience'][0]['title']} at {p['experience'][0]['company']} ({p['experience'][0]['period']}): {p['experience'][0]['work']}",
        ),
    ]
    for pr in p["projects"]:
        qa_pairs.extend(
            [
                (
                    f"Tell me about the {pr['name']} project.",
                    f"{pr['name']} is built with {pr['stack']}. {pr['summary']} {pr['metric']}",
                ),
                (
                    f"What tech stack was used for {pr['name']}?",
                    f"{pr['name']} uses {pr['stack']}.",
                ),
                (
                    f"What were the results or metrics for {pr['name']}?",
                    f"{pr['metric']}",
                ),
            ]
        )
    return [
        {
            "messages": [
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Context:\n{ctx}\n\nQuestion:\n{q}"},
                {"role": "assistant", "content": a},
            ]
        }
        for q, a in qa_pairs
    ]


def build_refusal_examples(p: dict, ctx: str, rng: random.Random) -> list[dict]:
    examples = []
    for q_tmpl, _ in MISSING_QUESTIONS:
        q = q_tmpl.format(name=p["name"])
        a = rng.choice(REFUSAL_TEMPLATES)
        examples.append(
            {
                "messages": [
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": f"Context:\n{ctx}\n\nQuestion:\n{q}"},
                    {"role": "assistant", "content": a},
                ]
            }
        )
    return examples


def main() -> None:
    rng = random.Random(42)
    all_examples = []

    for p in PROFILES:
        ctx = format_context(p)
        grounded = build_grounded_examples(p, ctx)
        refusals = build_refusal_examples(p, ctx, rng)
        # Repeat with slight shuffling to reach ~400 examples with ~28% refusals
        for _ in range(6):
            all_examples.extend(grounded)
        for _ in range(2):
            all_examples.extend(refusals)

    rng.shuffle(all_examples)
    out_path = Path(__file__).parent / "smriti_dataset.jsonl"
    with out_path.open("w", encoding="utf-8") as f:
        for ex in all_examples:
            f.write(json.dumps(ex, ensure_ascii=False) + "\n")

    total = len(all_examples)
    refusal_count = sum(
        1 for ex in all_examples if ex["messages"][2]["content"] in REFUSAL_TEMPLATES
    )
    print(f"Wrote {total} examples to {out_path} ({refusal_count} refusals, {refusal_count/total:.1%})")


if __name__ == "__main__":
    main()
