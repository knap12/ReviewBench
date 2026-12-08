import argparse
import json
from pathlib import Path
from .core import inspect_file, score


def main():
    parser = argparse.ArgumentParser(description='Static review and rubric scoring')
    sub = parser.add_subparsers(dest='command', required=True)
    inspect = sub.add_parser('inspect')
    inspect.add_argument('root', type=Path)
    inspect.add_argument('file')
    rubric = sub.add_parser('score')
    rubric.add_argument('input', type=Path)
    args = parser.parse_args()
    try:
        if args.command == 'inspect':
            result = inspect_file(args.root, args.file)
        else:
            data = json.loads(args.input.read_text(encoding='utf-8'))
            result = score(data['criteria'], data['evidence'])
    except (OSError, ValueError, KeyError, TypeError) as exc:
        parser.exit(2, f'error: {exc}\n')
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0

if __name__ == '__main__':
    raise SystemExit(main())
