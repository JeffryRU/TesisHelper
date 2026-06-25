"""Merge chapter files into a single .md then convert to .docx."""
import re
import subprocess
import sys
from datetime import date
from pathlib import Path


INDEX_PATH = Path("thesis/INDEX.md")
CHAPTERS_DIR = Path("thesis/chapters")
OUTPUT_MD = Path("thesis/thesis_completa.md")
EXPORTS_DIR = Path("exports")

NAV_BLOCK_RE = re.compile(r"\n*---\n[^\n]*\[INDEX\][^\n]*\n---\n*", re.MULTILINE)


def merge() -> None:
    if not INDEX_PATH.exists():
        print(f"No se encontró {INDEX_PATH}. Ejecuta split.py primero.", file=sys.stderr)
        sys.exit(1)

    index_text = INDEX_PATH.read_text(encoding="utf-8")
    # Extract ordered chapter filenames from INDEX.md links
    chapter_files = re.findall(r"\[.+?\]\(chapters/(.+?\.md)\)", index_text)

    if not chapter_files:
        print("No se encontraron capítulos en INDEX.md.", file=sys.stderr)
        sys.exit(1)

    parts: list[str] = []
    for filename in chapter_files:
        path = CHAPTERS_DIR / filename
        if not path.exists():
            print(f"Capítulo faltante: {path}", file=sys.stderr)
            sys.exit(1)
        text = path.read_text(encoding="utf-8")
        # Strip nav blocks before merging
        text = NAV_BLOCK_RE.sub("\n\n", text).strip()
        parts.append(text)

    OUTPUT_MD.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_MD.write_text("\n\n".join(parts) + "\n", encoding="utf-8")
    print(f"Merged: {OUTPUT_MD} ({len(chapter_files)} capítulos)")

    EXPORTS_DIR.mkdir(parents=True, exist_ok=True)
    output_docx = EXPORTS_DIR / f"tesis_{date.today()}.docx"
    result = subprocess.run(
        ["pandoc", str(OUTPUT_MD), "-o", str(output_docx)],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        print(f"pandoc error: {result.stderr}", file=sys.stderr)
        sys.exit(1)
    print(f"Export: {output_docx}")


if __name__ == "__main__":
    merge()
