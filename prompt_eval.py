import argparse
import json
import re
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Dict, List, Optional

def _lab_root() -> Path:
    """Portable: Uses the folder where the script is located."""
    return Path(__file__).parent.resolve()

def _resolve(p: str) -> Path:
    path = Path(p)
    return path if path.is_absolute() else (_lab_root() / path).resolve()

@dataclass
class Case:
    id: str
    input: str
    requires: List[str]  # phrases that must appear
    forbids: List[str]   # phrases that must not appear
    min_words: int = 0

def load_cases(path: Path) -> List[Case]:
    cases = []
    if not path.exists():
        print(f"!!! Error: Case file {path.name} not found.")
        return []
    with path.open("r", encoding="utf-8") as f:
        for line in f:
            if not line.strip(): continue
            o = json.loads(line)
            cases.append(Case(
                id=str(o.get("id", "unknown")),
                input=str(o.get("input", "")),
                requires=list(o.get("requires", [])),
                forbids=list(o.get("forbids", [])),
                min_words=int(o.get("min_words", 0))
            ))
    return cases

def call_model(prompt: str) -> str:
    """
    Model Gateway. 
    Replace this stub with your OpenAI, Anthropic, or local Ollama SDK call.
    """
    # Simulated response for demo purposes
    return f"Processed: {prompt[:50]}... [SIMULATED SUCCESS]"

def score_output(text: str, case: Case) -> Dict[str, Any]:
    low = text.lower()
    reasons = []
    
    # Word Count check
    wc = len(re.findall(r"\b\w+\b", text))
    if wc < case.min_words:
        reasons.append(f"length_fail({wc}<{case.min_words})")

    # Keyword requirements
    for r in case.requires:
        if r.lower() not in low:
            reasons.append(f"missing_req:{r}")

    # Forbidden keywords
    for fb in case.forbids:
        if fb.lower() in low:
            reasons.append(f"forbidden_content:{fb}")

    return {"pass": len(reasons) == 0, "reasons": reasons, "wc": wc}

def render_report(results: List[Dict[str, Any]]) -> str:
    total = len(results)
    passed = sum(1 for r in results if r["score"]["pass"])
    
    report = [
        "# 🧪 PromptEval Regression Report",
        f"- **Status:** {'🟢 PASS' if passed == total else '🔴 FAIL'}",
        f"- **Score:** {passed}/{total} ({int(passed/total*100)}%)",
        "\n## Detailed Results",
        "| ID | Status | Reasons | Word Count |",
        "|---|---|---|---|",
    ]
    
    for r in results:
        status = "✅" if r["score"]["pass"] else "❌"
        reasons = ", ".join(r["score"]["reasons"]) if r["score"]["reasons"] else "None"
        report.append(f"| {r['id']} | {status} | {reasons} | {r['score']['wc']} |")
    
    return "\n".join(report)

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cases", default="cases.jsonl")
    p.add_argument("--out", default="report.md")
    args = p.parse_args()

    cases = load_cases(_resolve(args.cases))
    results = []

    print(f"--- Running Eval on {len(cases)} cases ---")
    for c in cases:
        prompt = f"User Input: {c.input}\nAnswer:"
        output = call_model(prompt)
        score = score_output(output, c)
        results.append({"id": c.id, "score": score})

    report_md = render_report(results)
    _resolve(args.out).write_text(report_md, encoding="utf-8")
    print(f"SUCCESS: Report generated at {args.out}")

if __name__ == "__main__":
    main()