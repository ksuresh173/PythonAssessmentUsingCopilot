# Simple Copilot and Git workflow

## Context experiment
Use `employee_management/employee.py` as the target.
1. Experiment A: open only `employee.py`, ask Copilot to create the Employee model from a short comment, and save the first suggestion.
2. Experiment B: open `employee.py` and `tests/test_employee.py`, repeat with the detailed improved prompt from Prompt 1, and save the first suggestion.
3. Compare field correctness, validation, edge cases and test alignment. Record actual observations in `PROMPT_JOURNAL.md`.

## Suggestion discipline
For each real suggestion, record:
- **Accepted** — accepted unchanged after review.
- **Edited** — accepted with changes; explain what changed.
- **Rejected** — not used; provide a technical reason.

Do not mark the prepared source code as Copilot-generated unless you actually generated and accepted it through Copilot.

## Incremental commits
After creating a personal GitHub repository, run these commands from the project folder:

```bash
git init
git add README.md
git commit -m "docs: add employee project overview"

git add employee_management/employee.py
git commit -m "feat: add employee model and validation"

git add employee_management/employee_manager.py employee_management/__init__.py
git commit -m "feat: add in-memory employee operations"

git add tests/test_employee.py
git commit -m "test: cover employee model validation"

git add tests/test_employee_manager.py
git commit -m "test: cover employee management operations"

git add main.py
git commit -m "feat: add employee management demo"

git add PROMPT_JOURNAL.md COPILOT_WORKFLOW.md
git commit -m "docs: add Copilot prompt journal and workflow"

git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/employee-management-example.git
git push -u origin main
```

Replace `YOUR-USERNAME` with your own GitHub username. These commands create a real incremental history when you run them; no Git history or remote repository is fabricated in this ZIP.

## Verify
```bash
python -m unittest discover -s tests -v
python main.py
```
