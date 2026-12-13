# GitHub Copilot Prompt Journal — Employee Management

> Run these prompts in your own GitHub Copilot-enabled VS Code session. This file is a prompt plan, not proof that Copilot generated the current source. Replace the placeholders with the actual suggestion, what you did with it, and your observed score. Keep evidence such as screenshots if required by your trainer.

## Scoring method
Score the first suggestion before editing. Give 1 point for each:
1. Meets the stated requirement.
2. Handles relevant edge cases.
3. Uses correct Python syntax/API.
4. Validates input appropriately.
5. Is readable and maintainable.

Correctness percentage = points earned / 5 × 100. Record the actual score; do not use invented scores.

## Ten prompt experiments

### 1. Employee model
- Initial: `Create an employee class.`
- Improved: `Create a simple Python Employee dataclass with employee_id, name, email and department. Validate that the ID is positive and text fields are not blank. Reject an email without @. Use only the Python standard library.`
- Why changed: Specifies fields, validation and dependency constraints.
- Actual first-suggestion score: TBD / 5.
- Disposition (accepted/edited/rejected): TBD.
- What Copilot produced / reason: [Record your actual observation.]

### 2. Employee display
- Initial: `Add employee display.`
- Improved: `Add a __str__ method to Employee that returns employee ID, name, email and department in a readable single-line format. Do not change validation or field names.`
- Why changed: Defines exact output and limits unrelated changes.
- Actual score: TBD / 5.
- Disposition and reason: [Record actual result.]

### 3. Employee manager
- Initial: `Create employee manager.`
- Improved: `Create an EmployeeManager class that stores Employee objects in a dictionary keyed by employee_id. Keep data in memory; do not use a database or external package.`
- Why changed: Clarifies storage and scope.
- Actual score: TBD / 5.
- Disposition and reason: [Record actual result.]

### 4. Add employee
- Initial: `Add an employee.`
- Improved: `Implement add_employee(employee) in EmployeeManager. Reject a duplicate employee_id with ValueError; otherwise store the Employee object. Add a unit test for success and duplicate ID.`
- Why changed: Defines duplicate behavior and tests.
- Actual score: TBD / 5.
- Disposition and reason: [Record actual result.]

### 5. Find employee
- Initial: `Find employee by ID.`
- Improved: `Implement get_employee(employee_id) that returns the matching Employee or None when the ID does not exist. Do not raise an exception for a missing employee. Add tests for both cases.`
- Why changed: Makes missing-record behavior explicit.
- Actual score: TBD / 5.
- Disposition and reason: [Record actual result.]

### 6. Update employee
- Initial: `Update employee details.`
- Improved: `Implement update_employee(employee_id, name, email, department). If the ID is missing, raise ValueError. For an existing ID, create a validated Employee object and replace the stored record. Return the updated Employee.`
- Why changed: Specifies missing ID, validation and return behavior.
- Actual score: TBD / 5.
- Disposition and reason: [Record actual result.]

### 7. Delete employee
- Initial: `Delete employee.`
- Improved: `Implement delete_employee(employee_id) that removes the employee and returns True when a record was deleted, otherwise returns False. Use dict.pop safely and add tests for both outcomes.`
- Why changed: Defines predictable behavior for missing IDs.
- Actual score: TBD / 5.
- Disposition and reason: [Record actual result.]

### 8. List employees
- Initial: `Get all employees.`
- Improved: `Implement get_all_employees() returning a new list containing all stored Employee objects. Do not expose the internal dictionary. Add a test for the returned count.`
- Why changed: Specifies return type and protects internal storage.
- Actual score: TBD / 5.
- Disposition and reason: [Record actual result.]

### 9. Unit tests
- Initial: `Write employee tests.`
- Improved: `Using unittest only, test Employee creation and invalid ID, blank name and invalid email. Do not modify production code. Use clear test method names and assert the documented exception type.`
- Why changed: Names concrete test cases and prevents production-code changes.
- Actual score: TBD / 5.
- Disposition and reason: [Record actual result.]

### 10. Review for defects
- Initial: `Review this code.`
- Improved: `Review Employee and EmployeeManager for correctness only. Identify concrete defects involving duplicate IDs, missing IDs, invalid fields or accidental exposure of internal storage. Do not rewrite working code; explain each finding and propose a focused test.`
- Why changed: Narrows review scope and asks for evidence rather than a broad rewrite.
- Actual score: TBD / 5.
- Disposition and reason: [Record actual result.]

## Required rejection evidence
The assessment requires at least three rejected Copilot suggestions with technical justification. During your session, reject real suggestions where appropriate and record the exact suggestion and reason. Examples of valid technical reasons (only use if they match what Copilot actually suggested):
1. Rejected a list-based lookup that silently returns the wrong employee when duplicate IDs exist; dictionary keying enforces unique IDs.
2. Rejected catching broad `Exception`; it can hide programming errors and makes failures harder to diagnose.
3. Rejected returning the internal dictionary directly; callers could mutate manager state without using its methods.

## Results table

| Prompt | Initial score / 5 | Improved score / 5 | Actual change |
|---|---:|---:|---:|
| 1–10 | TBD | TBD | TBD |

Calculate the average initial and improved scores from your actual ten experiments. Report the difference in percentage points. Do not claim measurable improvement until the table is filled with observed results.

## Reflection (complete after experiments)
- What context helped Copilot most?
- Which prompt change improved the suggestion?
- What did you reject and why?
- Which generated lines did you edit?
- Can you explain the final code without Copilot?
