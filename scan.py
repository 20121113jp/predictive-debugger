#!/usr/bin/env python3
"""Predictive Debugger prototype: simple static checks."""
import ast
import sys
from pathlib import Path

def check_file(path: Path):
    src = path.read_text(encoding='utf-8')
    tree = ast.parse(src)
    issues = []
    for node in ast.walk(tree):
        if isinstance(node, ast.Call) and getattr(node.func, 'id', '') == 'eval':
            issues.append({'type': 'use-of-eval', 'lineno': node.lineno})
    return issues

def main():
    if len(sys.argv) < 2:
        print('usage: scan.py /path/to/project')
        sys.exit(2)
    root = Path(sys.argv[1])
    findings = {}
    for py in root.rglob('*.py'):
        try:
            issues = check_file(py)
            if issues:
                findings[str(py.relative_to(root))] = issues
        except Exception:
            continue
    import json
    print(json.dumps(findings, indent=2))

if __name__ == '__main__':
    main()
