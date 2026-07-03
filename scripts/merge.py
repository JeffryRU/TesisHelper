"""Merge chapter files into a single .md then convert to .docx.

Tras generar el .docx, SIEMPRE se verifica (no es opcional): que el archivo
exista, pese más de 0 bytes, y que tenga tantos encabezados de nivel 1 como
capítulos se fusionaron. Si algo no cuadra, el comando falla (exit 1) en vez
de reportar éxito a ciegas — la fuente de verdad es la herramienta, no quien
la invoca.

`--verify-only <docx>` re-verifica un export ya generado sin volver a fusionar.
"""
import argparse
import re
import sys
from datetime import date
from pathlib import Path


INDEX_PATH = Path("thesis/INDEX.md")
CHAPTERS_DIR = Path("thesis/chapters")
OUTPUT_MD = Path("thesis/thesis_completa.md")
EXPORTS_DIR = Path("exports")

NAV_BLOCK_RE = re.compile(r"\n*---\n[^\n]*\[INDEX\][^\n]*\n---\n*", re.MULTILINE)


def _expected_chapter_count() -> int:
    if not INDEX_PATH.exists():
        print(f"No se encontró {INDEX_PATH}. Ejecuta split.py primero.", file=sys.stderr)
        sys.exit(1)
    index_text = INDEX_PATH.read_text(encoding="utf-8")
    chapter_files = re.findall(r"\[.+?\]\(chapters/(.+?\.md)\)", index_text)
    if not chapter_files:
        print("No se encontraron capítulos en INDEX.md.", file=sys.stderr)
        sys.exit(1)
    return chapter_files


def verify(output_docx: Path, expected_sections: int) -> list[str]:
    """Re-lee el .docx generado y comprueba que sea un entregable real."""
    errors: list[str] = []
    if not output_docx.exists():
        errors.append(f"{output_docx} no existe.")
        return errors

    size = output_docx.stat().st_size
    if size == 0:
        errors.append(f"{output_docx} existe pero pesa 0 bytes.")
        return errors

    try:
        from docx import Document
    except ModuleNotFoundError:
        errors.append("python-docx no instalado: no se pudo contar secciones (pip/uv sync).")
        return errors

    doc = Document(str(output_docx))
    h1_count = sum(1 for p in doc.paragraphs if p.style and p.style.name == "Heading 1")
    if h1_count != expected_sections:
        errors.append(
            f"Se esperaban {expected_sections} secciones (Heading 1) según INDEX.md, "
            f"se encontraron {h1_count} en {output_docx}."
        )
    return errors


def merge() -> None:
    import subprocess

    chapter_files = _expected_chapter_count()

    parts: list[str] = []
    for filename in chapter_files:
        path = CHAPTERS_DIR / filename
        if not path.exists():
            print(f"Capítulo faltante: {path}", file=sys.stderr)
            sys.exit(1)
        text = path.read_text(encoding="utf-8")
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

    errors = verify(output_docx, len(chapter_files))
    if errors:
        print(f"✗ Verificación FALLIDA ({len(errors)} problema(s)):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        sys.exit(1)
    print(f"✓ Verificado: {output_docx} — {len(chapter_files)} secciones, {output_docx.stat().st_size} bytes.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Merge chapters into .docx (con verificación)")
    parser.add_argument(
        "--verify-only", metavar="DOCX",
        help="No fusiona; re-verifica un .docx ya generado contra el conteo de INDEX.md",
    )
    args = parser.parse_args()

    if args.verify_only:
        chapter_files = _expected_chapter_count()
        errors = verify(Path(args.verify_only), len(chapter_files))
        if errors:
            print(f"✗ Verificación FALLIDA ({len(errors)} problema(s)):", file=sys.stderr)
            for e in errors:
                print(f"  - {e}", file=sys.stderr)
            sys.exit(1)
        print(f"✓ Verificado: {args.verify_only} — {len(chapter_files)} secciones.")
        return

    merge()


if __name__ == "__main__":
    main()
