import json
from openai import OpenAI
from utils import clean_json_output

client = OpenAI()



def run_practice(code_text: str, practice_prompt: str, model="gpt-4o-mini"):
    prompt = practice_prompt.format(code_text=code_text)
    resp = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )
    raw = resp.choices[0].message.content.strip()
    content = clean_json_output(raw)

    try:
        return json.loads(content)
    except Exception:
        with open("practice_raw.txt", "w", encoding="utf-8") as f:
            f.write(raw)
        raise ValueError("❌ Practice LLM did not return valid JSON. See practice_raw.txt")
