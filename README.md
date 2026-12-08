# ReviewBench

[![ReviewBench CI](https://github.com/knap12/ReviewBench/actions/workflows/ci.yml/badge.svg)](https://github.com/knap12/ReviewBench/actions/workflows/ci.yml)
[![Docker Build and Test](https://github.com/knap12/ReviewBench/actions/workflows/docker.yml/badge.svg)](https://github.com/knap12/ReviewBench/actions/workflows/docker.yml)
![Python](https://img.shields.io/badge/Python-3.11%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)

## Overview

ReviewBench is a Python-based software engineering evaluation toolkit designed for static code inspection, weighted rubric validation, and reproducible software testing.

It is an early-stage, AI-assisted portfolio project demonstrating engineering practices relevant to AI code evaluation, technical quality assurance, and software maintenance.

## Key Features

- Static Python code analysis using AST inspection
- Weighted evaluation rubric validation
- Deterministic code review findings
- Source code hashing
- Command-line interface
- Security-conscious input and path validation
- Automated unit and regression testing
- GitHub Actions continuous integration
- Verified Docker-based testing environments
- Structured contribution and code review guidelines

## Technology Stack

- Python 3.11+
- Abstract Syntax Trees (AST)
- JSON
- Pytest
- GitHub Actions
- Docker
- Git and GitHub

## Quick Start

Python 3.11 or higher is required. The toolkit has no external runtime dependencies.

### Clone the Repository

```bash
git clone https://github.com/knap12/ReviewBench.git
cd ReviewBench
```

### Run Automated Tests

```bash
python -m unittest discover -s tests -v
```

### Inspect Python Source Code

```bash
python -m reviewbench.cli inspect reviewbench core.py
```

### Evaluate a Weighted Rubric

```bash
python -m reviewbench.cli score examples/rubric.json
```

### Docker Environment

```bash
docker build -t reviewbench .
docker run --rm --network none reviewbench
```

## Project Structure

```text
ReviewBench/
├── .github/
│   ├── ISSUE_TEMPLATE/
│   │   ├── bug_report.md
│   │   └── feature_request.md
│   ├── workflows/
│   │   ├── ci.yml
│   │   └── docker.yml
│   ├── CODEOWNERS
│   └── pull_request_template.md
├── examples/
│   ├── rubric.json
│   └── TASK.md
├── reviewbench/
│   ├── __init__.py
│   ├── cli.py
│   └── core.py
├── tests/
│   ├── test_cli.py
│   └── test_core.py
├── .gitignore
├── CONTRIBUTING.md
├── Dockerfile
├── LICENSE
├── pyproject.toml
└── README.md
```

## Architecture

The core module provides static AST checks and strict weighted rubric validation.

The CLI module handles input, output, and error reporting.

Static inspection returns a source hash and sorted findings. Evaluation scores require explicit boolean evidence for every criterion rather than automatically inferring correctness.

The included evaluation example is synthetic and intended to demonstrate the scoring workflow.

## Engineering and Evaluation Principles

- Reproducibility
- Deterministic evaluation
- Evidence-based scoring
- Regression prevention
- Maintainable code
- Security-conscious design
- Transparent technical reasoning
- Human oversight

## Testing and Continuous Integration

GitHub Actions automatically runs the test suite across Python 3.11 and 3.12.

The CI workflow includes automated testing and code coverage reporting.

GitHub Actions CI has successfully passed on Python 3.11 and 3.12. Docker image construction and isolated container testing have also been verified through GitHub Actions.

## Security and Limitations

Candidate code is not executed during static inspection.

AST warnings are heuristic findings, not definitive security verdicts. Aliases and indirect calls may not be detected.

Path containment assumes a trusted, stable local workspace rather than concurrent hostile filesystem modifications.

Resource isolation should be used when handling untrusted inputs.

Docker runs the toolkit's own tests rather than arbitrary candidate submissions.

Human reviewers must validate findings and scoring evidence.

This project does not claim production security, established benchmark accuracy, widespread adoption, or historical open-source maintainer experience.

## Development Roadmap

Planned improvements include:

- Git diff and pull request analysis
- Cyclomatic complexity analysis
- Expanded regression test coverage
- Mutation testing
- Dependency vulnerability scanning
- Performance benchmarking
- Additional engineering evaluation scenarios
- Structured evaluation reporting
- Persistent evaluation history
- REST API integration

## Contributing

Contributions, bug reports, technical feedback, and feature proposals are welcome.

Please review CONTRIBUTING.md and examples/TASK.md before submitting changes.

## License

Released under the MIT License. See LICENSE for details.

## Maintainer

GitHub: [knap12](https://github.com/knap12)
