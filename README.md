# ISM2411 — Python for Business

**Name:** Aidan Morris

**Semester:** Fall 2026

## About This Repo

This repository contains my weekly lab submissions for ISM2411. Each folder
corresponds to a module.

## Modules

- `week07/` — Functions: calculate tax, apply discounts, and compute final price
- `week10/` — Lists, tuples, inventory, and sales exercises
- `week11/` — Dictionary-based customer and pricing exercises
- `week12/` — Read sales data from a CSV and write a cleaned report
- `week13/` — Load and explore retail sales data with pandas
- `week14/` — Clean a messy sales CSV with pandas

## How to Run

Open a terminal in the repository and run:

```powershell
python week12/csv_practice.py
py -3.13 week13/explore.py
py -3.13 week14/clean.py
```

## Reflection

### 1. Commit history

```text
98ad479 add README with module listing and run instructions
f904d7b add module 7 functions: calculate_tax, apply_discount, final_price
efb1f8c add .gitignore for Python and OS files
ad74441 Initial commit
```

Clear, focused commit messages show that I break work into understandable
steps and document what each change accomplishes. That makes the project
history easier for a teammate or reviewer to follow.

### 2. How Git changes my editing workflow

Git encourages me to make a small, coherent change, test it, and commit it
with a descriptive message instead of making many unrelated edits at once.
I can review what changed and return to a previous working version if a new
edit causes a problem.

### 3. A personal `.gitignore` addition

I would add `*.code-workspace` for local VS Code workspace files. They may
contain machine-specific folder paths or editor settings that are not useful
to other people working with the repository.
