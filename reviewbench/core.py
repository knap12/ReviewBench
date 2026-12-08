"""Static checks only; never execute candidate code."""
import ast
import hashlib
from pathlib import Path


def inspect_file(root: Path, relative: str) -> dict:
    root = root.resolve(strict=True)
    path = (root / relative).resolve(strict=True)
    if not path.is_relative_to(root) or Path(relative).is_absolute():
        raise ValueError("path must remain inside workspace")
    if path.suffix != '.py' or not path.is_file():
        raise ValueError("expected a Python source file")
    with path.open('rb') as stream:
        data = stream.read(1_000_001)
    if len(data) > 1_000_000:
        raise ValueError("file exceeds 1 MB limit")
    findings = []
    try:
        tree = ast.parse(data)
    except (SyntaxError, ValueError, UnicodeError) as exc:
        findings.append({'rule': 'syntax', 'line': getattr(exc, 'lineno', None), 'severity': 'error'})
    else:
        for node in ast.walk(tree):
            if isinstance(node, ast.ExceptHandler) and node.type is None:
                findings.append({'rule': 'bare-except', 'line': node.lineno, 'severity': 'warning'})
            if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in ('eval', 'exec'):
                findings.append({'rule': 'dynamic-execution', 'line': node.lineno, 'severity': 'warning'})
    return {'file': relative, 'sha256': hashlib.sha256(data).hexdigest(), 'findings': sorted(findings, key=lambda x: (x['line'] or 0, x['rule']))}


def score(criteria: list, evidence: dict) -> dict:
    if not isinstance(criteria, list) or not criteria or not isinstance(evidence, dict):
        raise ValueError('expected nonempty criteria list and evidence object')
    ids = set()
    total = earned = 0
    for item in criteria:
        if not isinstance(item, dict):
            raise ValueError('invalid criterion')
        key, weight = item.get('id'), item.get('weight')
        if not isinstance(key, str) or not key.strip() or key in ids or type(weight) is not int or weight <= 0:
            raise ValueError('invalid or duplicate criterion')
        ids.add(key)
        total += weight
        if type(evidence.get(key)) is not bool:
            raise ValueError(f'missing or invalid evidence: {key}')
        earned += weight * evidence[key]
    if set(evidence) != ids:
        raise ValueError('unexpected evidence keys')
    return {'earned': earned, 'possible': total, 'percent': round(100 * earned / total, 2)}
