# Simple data analysis script

# llm split here
import pandas as pd
import matplotlib.pyplot as plt

# llm split here
def load_data(path):
    """Load CSV file into a pandas DataFrame."""
    return pd.read_csv(path)

# llm split here
def summarize_data(df):
    """Summarize numeric columns."""
    return df.describe()

# llm split here
def plot_column(df, column):
    """Plot histogram of a column."""
    plt.hist(df[column])
    plt.title(f"Distribution of {column}")
    plt.show()

# llm split here
# This is where we adapt for notebooks
# llm replace main with code that runs in a cell
if __name__ == "__main__":
    df = load_data("data.csv")
    print(summarize_data(df))
    plot_column(df, "age")
