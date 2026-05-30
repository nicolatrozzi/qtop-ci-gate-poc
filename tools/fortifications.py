#!/usr/bin/env python3
"""Small source-health check for the proof repository."""

import ast
import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def main():
    for dirpath, dirnames, filenames in os.walk(str(ROOT)):
        dirnames[:] = [name for name in dirnames if name not in {".git", "artifacts", "__pycache__"}]
        for filename in filenames:
            if not filename.endswith(".py"):
                continue
            path = Path(dirpath) / filename
            tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path.relative_to(ROOT)))
            for node in ast.walk(tree):
                if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == "eval":
                    print("%s:%s eval() is not allowed" % (path.relative_to(ROOT), getattr(node, "lineno", "?")))
                    return 1
    print("fortifications: ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

