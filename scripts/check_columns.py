#!/usr/bin/env python3
"""Compare documented column cards with DISPLAY_COLUMNS without importing the app."""

from __future__ import annotations

import argparse
import ast
import re
import sys
from pathlib import Path


HEADING = re.compile(
    r"^###\s+YM-\d+\..*—\s+`([a-z0-9_]+)`"
    r"(?:\s+\{\s*#[a-z0-9_-]+\s*\})?\s*$",
    re.MULTILINE,
)


def read_display_columns(path: Path) -> list[str]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in tree.body:
        if isinstance(node, ast.AnnAssign) and isinstance(node.target, ast.Name):
            if node.target.id == "DISPLAY_COLUMNS" and node.value is not None:
                value = ast.literal_eval(node.value)
                if isinstance(value, list) and all(isinstance(item, str) for item in value):
                    return value
    raise ValueError(f"DISPLAY_COLUMNS не найден в {path}")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("columns_file", type=Path)
    parser.add_argument(
        "--guide",
        type=Path,
        default=Path("docs/guides/yandex-market-orders.md"),
    )
    args = parser.parse_args()

    expected = read_display_columns(args.columns_file)
    documented = HEADING.findall(args.guide.read_text(encoding="utf-8"))

    if expected != documented:
        print("Колонки гайда не совпадают с DISPLAY_COLUMNS.", file=sys.stderr)
        print(f"UI ({len(expected)}): {expected}", file=sys.stderr)
        print(f"Гайд ({len(documented)}): {documented}", file=sys.stderr)
        return 1

    print(f"OK: все {len(expected)} колонок описаны в правильном порядке.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
