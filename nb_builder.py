import json
from pathlib import Path

def build_notebook(tutorial: dict, practice: dict, output_path: str):
    cells = []

    # Big Picture
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [tutorial["BigPicture"] + "\n"]
    })

    # Sections
    for sec in tutorial["Sections"]:
        cells.append({
            "cell_type": "markdown",
            "metadata": {},
            "source": [f"## {sec['Title']}\n\n{sec['Explanation']}\n"]
        })
        cells.append({
            "cell_type": "code",
            "metadata": {},
            "execution_count": None,
            "outputs": [],
            "source": sec["Code"].splitlines(keepends=True)
        })

    # Summary
    cells.append({
        "cell_type": "markdown",
        "metadata": {},
        "source": [tutorial["Summary"] + "\n"]
    })

    # Practice section
    for ex in practice["Exercises"]:
        cells.append({
            "cell_type": "markdown",
            "metadata": {},
            "source": [f"**Practice:** {ex['Question']}\n"]
        })
        cells.append({
            "cell_type": "code",
            "metadata": {},
            "execution_count": None,
            "outputs": [],
            "source": ["# Your solution here\n"]
        })
        cells.append({
            "cell_type": "code",
            "metadata": {"collapsed": True},
            "execution_count": None,
            "outputs": [],
            "source": ex["Solution"].splitlines(keepends=True)
        })

    nb = {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python", "file_extension": ".py"}
        },
        "nbformat": 4,
        "nbformat_minor": 5
    }

    Path(output_path).write_text(json.dumps(nb, indent=2), encoding="utf-8")
    print(f"✅ Notebook saved to {output_path}")
