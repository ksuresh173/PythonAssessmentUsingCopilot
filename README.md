# Employee Management (Simple Python Example)

A deliberately small employee model project for practicing GitHub Copilot inline suggestions and comment-driven prompting.

## Scope
- `Employee`: a simple Python dataclass.
- `EmployeeManager`: in-memory add, view, update and delete operations.
- Basic validation and `unittest` tests.
- No database, REST API, framework or third-party dependency.

## Run
Python 3.10 or newer:

```bash
python -m unittest discover -s tests -v
python main.py
```

## Suggested review
Understand the model fields, validation, dictionary storage, and each CRUD method. Try changing or adding one field yourself after the first Copilot exercise.

## Assessment evidence
`PROMPT_JOURNAL.md` contains ten prompt experiments to run in your own GitHub Copilot-enabled VS Code session. The prompt examples and scoring rubric are prepared, but the Copilot outputs, accepted/edited/rejected statuses, scores, and screenshots must be updated from your actual session. Do not represent the examples as verified Copilot transcripts.
