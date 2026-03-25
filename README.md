# 🧪 PromptEval - LLM Quality & Regression Harness

> **Vibes are not a Strategy.** A data-driven testing framework designed to transition prompt engineering from "trial-and-error" iteration to a rigorous, verifiable experiment loop.

In the world of LLM Ops, a single-word change in a prompt can silently degrade output quality across thousands of edge cases. **PromptEval** provides the "Unit Testing" layer for language models. By running prompts against standardized JSONL test suites and applying heuristic scoring, it ensures that every iteration is a measurable improvement and that no regressions are shipped to production.

## 🚀 Key Features

* **Automated Heuristic Scoring:** Validates model outputs against deterministic criteria, including keyword requirements, forbidden content, and length constraints.
* **JSONL Test-Suite Management:** Uses the industry-standard JSONL format to manage diverse test vectors, making it compatible with major evaluation datasets.
* **Regression Visibility:** Generates professional Markdown "Regression Reports" that highlight pass/fail rates and specific failure vectors for immediate debugging.
* **Model Agnostic:** Features a modular gateway design, allowing for seamless integration with OpenAI, Anthropic, or local inference engines like Ollama.

## 🛠️ Tech Stack

* **Language:** Python 3.12 (Standard Library)
* **Logic:** Heuristic-based Validation, Pattern Matching
* **Data Format:** JSON Lines (JSONL)

## ⚙️ How to Run

### 1. Clone the Repository
```bash
git clone https://github.com/satsonmusic/PromptEval.git
cd PromptEval
```