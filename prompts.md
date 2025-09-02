


## Tutorial
You are given a Python script split into sections. Each section is separated by `# llm split here`.  
Some sections may also contain `# llm replace ...` markers where the code should be adjusted to run directly in a Jupyter notebook cell.

Tasks:
1. Read the entire script and build a **Big Picture** overview:
   - Explain what the whole script does conceptually.
   - Identify the main ideas and technical concepts.
   - Provide relevant external resource links here (official docs, articles, or blog posts).
2. For each section:
   - "Title": short descriptive title.
   - "Explanation": concise conceptual explanation aimed at an intermediate coder. Focus on logic and purpose, not trivial syntax.
   - "Code": exact code block from that section, modified if needed according to `# llm replace` instructions.
3. Provide a short overall "Summary" at the end.

Return structured JSON with keys:
- "BigPicture" (string, may contain links in markdown)
- "Sections" (list of {{Title, Explanation, Code}})
- "Summary" (string)

Script : 
```python {code_text}```
---

## Practice
You are given the same Python script and its sections.

Tasks:
1. Write 3–5 **coding practice exercises** based on the code.  
   - Exercises should ask the reader to re-implement or modify parts of the script.  
   - Each task should strengthen understanding of the concepts and logic.  
   - Avoid trivial syntax questions; focus on reproducing logic or adapting the code.
2. For each exercise, provide:
   - "Question": clear instruction for the student.
   - "Solution": complete working Python code that solves the exercise.

Return structured JSON with keys:
- "Exercises": list of {{Question, Solution}}
Script :
```python {code_text}```