import sys
from pathlib import Path
from splitter import split_script
from tutorial_llm import run_tutorial
from practice_llm import run_practice
from nb_builder import build_notebook

def load_prompts(md_path="prompts.md"):
    prompts = {}
    current_key = None
    current_lines = []
    with open(md_path, "r", encoding="utf-8") as f:
        for line in f:
            if line.startswith("## "):
                if current_key:
                    prompts[current_key] = "".join(current_lines).strip()
                current_key = line.strip("# \n")
                current_lines = []
            else:
                current_lines.append(line)
        if current_key:
            prompts[current_key] = "".join(current_lines).strip()
    return prompts

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py script.py [output.ipynb] [prompts.md]")
        sys.exit(1)

    py_file = sys.argv[1]
    out_file = sys.argv[2] if len(sys.argv) > 2 else Path(py_file).with_suffix(".ipynb")
    md_file = sys.argv[3] if len(sys.argv) > 3 else "prompts.md"
    
    print("📂 Reading Python file...",py_file)
    blocks, code_text = split_script(py_file)
    print(f"📏 Script length: {len(code_text)} chars, {len(blocks)} blocks")

    prompts = load_prompts(md_file)
    
    print("🤖 Running tutorial LLM...")
    tutorial = run_tutorial(code_text, prompts["Tutorial"])
    
    
    print("📝 Running practice LLM...")
    practice = run_practice(code_text, prompts["Practice"])
    
    print("📐 Building notebook...")
    build_notebook(tutorial, practice, out_file)

if __name__ == "__main__":
    main()
