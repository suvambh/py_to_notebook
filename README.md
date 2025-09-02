# 📝 py-to-notebook Tutorial Generator

This project converts a Python script into a **structured Jupyter Notebook tutorial** using LLMs.
The pipeline takes raw `.py` code, splits it into sections, generates conceptual explanations, coding practice exercises, and assembles everything into a well-structured notebook. 

Good for an initial version.

---

## Features

* **Code Splitting**

  * Splits Python scripts into logical sections using markers like `# llm split here` or `# llm replace ...`.
  * Ensures sections remain coherent (no cutting inside functions or classes).

* **Tutorial Generation**

  * Passes the full script and sections to an LLM to create:

    * **Big Picture overview** (with external links).
    * **Explanations** of each section for intermediate coders.
    * **Summary** of the whole program.

* **Practice Exercises**

  * A second LLM pass generates 3–5 coding practice problems.
  * Exercises focus on reimplementing or modifying logic.
  * Includes a complete **answer key**.

* **Notebook Builder**

  * Combines code, explanations, and exercises into a `.ipynb`.
  * Explanations are Markdown cells, code is preserved in Code cells.
  * Practice questions and solutions appear at the end.

---

## Project Structure

```
py_to_notebook/
│
├── main.py              # Entry point (runs the full pipeline)
├── splitter.py          # Splits code based on markers
├── tutorial_llm.py      # Generates explanations + tutorial JSON
├── practice_llm.py      # Generates coding practice JSON
├── nb_builder.py        # Assembles notebook cells from JSON
├── prompts.md           # Stores all LLM prompts (Tutorial, Practice, etc.)
└── README.md            # This file
```

---

## ⚙️ Installation

1. Clone the repo:

   ```bash
   git clone https://github.com/your-username/py-to-notebook.git
   cd py-to-notebook
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Set up your OpenAI API key:

   ```bash
   export OPENAI_API_KEY="your_api_key_here"
   ```

---

## ▶️ Usage

To convert a Python script into a Jupyter Notebook tutorial:

```bash
python main.py myscript.py output.ipynb
```

* `myscript.py`: your input Python script.
* `output.ipynb`: generated Jupyter Notebook.

Example:

```bash
python main.py examples/example.py tutorial.ipynb
```

---

## ✨ Example Workflow

1. Write your Python code with **split markers**:
   See examples folder 

2. Run the generator:

   ```bash
   python main.py eaxmples/example.py out.ipynb
   ```

3. Open `out.ipynb` in Jupyter → you’ll see:

   * Explanations of each section
   * Big picture overview + summary
   * Practice questions with solutions

---
