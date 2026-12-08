# Example engineering task: fail closed on incomplete rubric evidence

Scenario: a scoring pipeline previously treated omitted criteria as false, conflating missing evaluation with failure. Require exactly one boolean observation for each unique criterion and reject unknown observations. Positive integer weights only; reject booleans as weights.

Acceptance: correct weighted score, rejection of missing/extra observations, duplicate IDs and invalid types. Reference implementation: `reviewbench/core.py: score`. Regression tests: `tests/test_core.py`. Reviewers should independently check rounding, malformed inputs and error handling. This is a synthetic example, not a historical issue or actual pull request.
