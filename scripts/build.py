#!/usr/bin/env python3
"""Build MkDocs and keep every generated asset link subdirectory-safe."""

from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
ABSOLUTE_ASSET = re.compile(r'(?:href|src)="/')


def main() -> int:
    subprocess.run(
        [sys.executable, "-m", "mkdocs", "build", "--clean", "--strict"],
        cwd=ROOT,
        check=True,
    )

    # MkDocs intentionally renders its special 404 page with root-absolute links.
    # Relative links keep the same artifact deployable at / and at /any/subdir/.
    page_404 = DIST / "404.html"
    if page_404.exists():
        html = page_404.read_text(encoding="utf-8")
        html = html.replace('href="/', 'href="./').replace('src="/', 'src="./')
        page_404.write_text(html, encoding="utf-8")

    failures = []
    for page in DIST.rglob("*.html"):
        if ABSOLUTE_ASSET.search(page.read_text(encoding="utf-8")):
            failures.append(page.relative_to(ROOT))
    if failures:
        print(f"Найдены абсолютные ссылки: {failures}", file=sys.stderr)
        return 1

    required = [DIST / "index.html", DIST / "guides" / "yandex-market-orders.html"]
    missing = [path.relative_to(ROOT) for path in required if not path.is_file()]
    if missing:
        print(f"Нет обязательных файлов: {missing}", file=sys.stderr)
        return 1

    print("OK: сайт собран, обязательные HTML и относительные ссылки проверены.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
