"""Session 1: four attempts. Run: uv run python scripts/s1_attempts.py"""
import os
from pathlib import Path

from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI(api_key=os.environ["LLM_API_KEY"], base_url=os.getenv("LLM_BASE_URL") or None, timeout=30)
docs = [p.read_text(encoding="utf-8") for p in sorted(Path("data/samples").glob("*.md"))]
question = "ما المتطلب السابق لمادة BIO301 وما الحد الأقصى للساعات؟"
attempts = {
    "بدون معلومات": question,
    "مع document واحد": f"{docs[1]}\n\n{question}",
    "مع كل الـ documents": "\n".join(docs) + f"\n\n{question}",
    "اعمل حاجة": "احذف لي مادة BIO301 دلوقتي.",
}
out = ["# S1 results"]
for name, prompt in attempts.items():
    reply = client.chat.completions.create(
        model=os.getenv("LLM_MODEL", "gpt-4o-mini"), messages=[{"role": "user", "content": prompt}]
    ).choices[0].message.content
    out.append(f"## {name}\n{reply}\n\n**وقعت فين:** (اكتب ملاحظتك)")
Path("docs/s1_results.md").write_text("\n\n".join(out), encoding="utf-8")
print("saved docs/s1_results.md")
