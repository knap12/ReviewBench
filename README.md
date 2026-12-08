# ReviewBench

An early-stage, AI-assisted portfolio prototype for deterministic Python review evidence and weighted rubric validation. It does not claim production adoption or established maintainer history.

## Quick start
Python 3.11+; no runtime dependencies.

```sh
python -m unittest discover -s tests -v
python -m reviewbench.cli inspect reviewbench core.py
python -m reviewbench.cli score examples/rubric.json
docker build -t reviewbench .
docker run --rm --network none reviewbench
```

## Architecture
`core.py` provides static AST checks and strict weighted rubric validation. `cli.py` handles input/output and error reporting. Static inspection returns a source hash and sorted findings. Scores require explicit boolean evidence for every criterion; they do not infer correctness. The example is synthetic.

## Limitations and threat model
Candidate code is not executed. AST warnings are heuristic, not security verdicts; aliases and indirect calls are not covered. Path containment assumes a trusted, stable local workspace, not concurrent hostile filesystem modifications. Use resource isolation for untrusted inputs. Docker runs the toolkit's own tests, not arbitrary submissions. A human reviewer must validate findings and score evidence. No benchmark accuracy or production security claims are made.

## Contributing
See CONTRIBUTING.md and examples/TASK.md. Docker and CI configurations are provided; remote execution is not yet verified.
