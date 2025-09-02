import json
from openai import OpenAI

client = OpenAI()

def run_tutorial(code_text: str, tutorial_prompt: str, model="gpt-4o-mini"):
    """Generate tutorial JSON from full code."""
    prompt = tutorial_prompt.format(code_text=code_text)
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    content = resp.choices[0].message.content.strip()

    # 🧹 Clean Markdown fences if present
    if content.startswith("```"):
        content = content.strip("`")  # remove leading/trailing backticks
        content = content.split("\n", 1)[-1]  # drop ```json line
        if content.endswith("```"):
            content = content.rsplit("```", 1)[0].strip()

    try:
        return json.loads(content)
    except Exception:
        with open("tutorial_raw.txt", "w", encoding="utf-8") as f:
            f.write(content)
        raise ValueError("❌ Tutorial LLM did not return valid JSON. See tutorial_raw.txt")
