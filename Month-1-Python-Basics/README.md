# Month 1: Python Basics and Data Manipulation

This folder has my Month 1 work for the Skybrisk Data Science Internship. It
covers Python basics, data structures, data manipulation with NumPy and
Pandas, and data visualization with Matplotlib and Seaborn.

## Folder structure

Each week has the same layout:

- `theory/`: my study notes
- `exercises/`: practice scripts
- `client-project/`: the main project for that week
- `summary.md`: summary of the concepts I learned

| Week | Topic | Client project |
|------|-------|----------------|
| 1 | Python basics | Average temperature script |
| 2 | Data structures and functions | Data cleaning script |
| 3 | NumPy and Pandas | Clean and aggregate a student performance dataset |
| 4 | Matplotlib and Seaborn | Visualization dashboard |

## Setup

You need Python 3.9 or newer.

```bash
# from the root of the repository
pip install -r requirements.txt
```

Optionally, use a virtual environment first:

```bash
python -m venv .venv
source .venv/bin/activate      # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

## How to run the client projects

Run each script from inside its own `client-project` folder, because the data
files are loaded with relative paths.

**Week 1: average temperature**
```bash
cd Month-1-Python-Basics/Week-1-Python-Basics/client-project
python