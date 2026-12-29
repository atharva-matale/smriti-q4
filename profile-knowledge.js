/**
 * profile-knowledge.js
 * ────────────────────
 * Generic Template for User Profile & Resume Knowledge Base.
 * 
 * Replace the template entries below with your own details.
 * The fuzzy matching engine handles typos, abbreviations, and informal phrasing,
 * strictly enforcing the Zero-Hallucination Guardrail policy.
 */

export const PROFILE_KNOWLEDGE = [
  {
    topic: "identity",
    title: "About Atharva P. Matale",
    keywords: [
      "who", "name", "about", "yourself", "urself", "introduce", "intro",
      "profile", "bio", "tell me about", "who are you", "who is",
      "assistant", "representative", "background", "summary", "atharva", "matale"
    ],
    answer: "Atharva P. Matale is a Machine Learning and Founding Software Engineer specializing in custom SLM frameworks, model quantization, edge inference, and computer vision."
  },
  {
    topic: "contact",
    title: "Contact & Social Links",
    keywords: [
      "contact", "email", "reach", "hire", "get in touch", "connect", "mail",
      "github", "linkedin", "social", "links", "handle", "message", "twitter"
    ],
    answer: "You can reach Atharva directly via:\n• Email: atharvamatale2907@gmail.com\n• GitHub: github.com/oasis-parzival\n• LinkedIn: linkedin.com/in/atharvamatale"
  },
  {
    topic: "education",
    title: "Education",
    keywords: [
      "education", "degree", "college", "university", "school", "bachelor", "be",
      "sies", "computer engineering", "study", "studied", "academics", "undergrad", "graduate"
    ],
    answer: "Atharva holds a Bachelor of Engineering in Computer Engineering from SIES Graduate School of Technology, Navi Mumbai, India."
  },
  {
    topic: "skills_all",
    title: "Technical Skills",
    keywords: [
      "skills", "technologies", "tech", "stack", "frameworks", "tools",
      "libraries", "languages", "what do you know", "expertise", "competencies",
      "pytorch", "onnx", "quantization", "python"
    ],
    answer: "Technical skillset covers:\n• Core Foundations: Deep Learning, Machine Learning, Computer Vision, Algorithms, Applied Mathematics, Discrete Mathematics, Databases.\n• Frameworks & Libraries: PyTorch, MediaPipe, Hugging Face (Transformers, Accelerate), ONNX Runtime, OpenCV, Scikit-learn, NumPy, Pandas.\n• Optimization & Deployment: Model Quantization (GGUF, AWQ), Layer Pruning, Context-Window Management, Edge Inference Execution, Token Density Optimization.\n• Languages & Architecture: Python, C++, JavaScript (ES6+), SQL, Vector Databases (ChromaDB / Pinecone), WebSockets, REST APIs."
  },
  {
    topic: "experience_all",
    title: "Work Experience Overview",
    keywords: [
      "experience", "experoience", "work", "job", "career", "employment",
      "roles", "history", "internship", "intern", "worked", "companies",
      "where have you worked", "zenher", "research"
    ],
    answer: "Professional Experience:\n1. Founding Software Engineer - Machine Learning at Zenher, Mumbai, India (July 2025 - May 2026): Architected an end-to-end predictive menstruation ML pipeline and custom SLM framework, boosting model inference efficiency by 23%. Engineered a Perplexity-inspired web-integrated search engine that reduced data retrieval latency by 30% and saved $1,200+ in monthly API token overhead.\n2. Deep Learning Research Intern - Dept. of AI & ML at SIES Graduate School of Technology, Navi Mumbai, India (June 2025 - July 2025): Engineered a computer vision pipeline using custom spatial state estimation algorithms to map human kinematics for BCI-inspired assistive control, reducing processing overhead by 35% and stabilizing high-dimensional pose estimation at 94% spatial precision."
  },
  {
    topic: "projects_all",
    title: "Projects",
    keywords: [
      "projects", "portfolio", "what have you built", "built", "apps",
      "creations", "software", "portfolio projects", "showcase", "signbridge", "bicepcurls", "ide"
    ],
    answer: "Featured Projects:\n1. SignBridge: Indian Sign Language translation engine optimised with ONNX and native JavaScript, compressing model footprint by 40% for client-side webcam-based translation with near-zero latency (<10 ms).\n2. BicepCurls-IDE: Web-based multi-agent AI IDE featuring automated code generation, real-time context-aware debugging, and self-correcting execution runtimes that cut software prototyping loops by 45%."
  },
  {
    topic: "achievements",
    title: "Achievements & Awards",
    keywords: [
      "achievements", "awards", "hackathon", "winner", "honors", "recognition",
      "cognition", "bhualert"
    ],
    answer: "Winner - Cognition 2025. Developed BHUALERT, a predictive geo-safety system integrating custom Distributed Acoustic Sensing (DAS) and computer vision to detect early-stage open-pit mining instabilities, achieving 96% detection accuracy and <45 ms early-warning response latency."
  },
  {
    topic: "open_source",
    title: "Publications & Open Source",
    keywords: [
      "publications", "open source", "caio", "pypi", "sdk", "package", "paper", "token"
    ],
    answer: "CAIO (Cost-Aware Inference Orchestration): Open-source Python SDK and optimisation layer that scales token density based on prompt complexity, reducing LLM inference costs by 35% and lowering context-window overhead. Available on PyPI."
  }
];

/**
 * Normalizes text: lowercase, remove special characters, collapse whitespace.
 */
function cleanText(text) {
  return text.toLowerCase().replace(/[^a-z0-9\s]/g, " ").replace(/\s+/g, " ").trim();
}

/**
 * Fuzzy keyword matcher with zero-hallucination guardrail fallback.
 */
export function queryProfile(userQuery) {
  if (!userQuery || typeof userQuery !== "string") return null;

  const rawClean = cleanText(userQuery);
  if (!rawClean) return null;

  // Typo & synonym expansion
  const queryWithSynonyms = rawClean
    .replace(/experoience|experince|experiance/g, "experience")
    .replace(/aboyt|abot|abt/g, "about")
    .replace(/urself|your self/g, "yourself")
    .replace(/projcts|proj/g, "projects")
    .replace(/educaton|clg|colg/g, "education")
    .replace(/skils|skil/g, "skills");

  const normalizedTokens = queryWithSynonyms.split(" ").filter(w => w.length > 1);

  let bestMatch = null;
  let highestScore = 0;

  for (const item of PROFILE_KNOWLEDGE) {
    let score = 0;

    // Check exact keyword phrases
    for (const kw of item.keywords) {
      if (queryWithSynonyms.includes(kw) || rawClean.includes(kw)) {
        score += kw.includes(" ") ? 6 : 3;
      }
    }

    // Check token overlap
    for (const token of normalizedTokens) {
      for (const kw of item.keywords) {
        if (kw === token) {
          score += 2;
        } else if (kw.length > 4 && (kw.startsWith(token) || token.startsWith(kw))) {
          score += 1.5;
        }
      }
      if (item.answer.toLowerCase().includes(token)) {
        score += 0.4;
      }
    }

    if (score > highestScore) {
      highestScore = score;
      bestMatch = item;
    }
  }

  // Strict score threshold
  if (highestScore >= 2.0 && bestMatch) {
    return bestMatch.answer;
  }

  // ZERO-HALLUCINATION GUARDRAIL:
  return "That information is not specified on the resume. You can connect directly via email or LinkedIn to learn more.";
}
