"""Split a single .md file into chapter files with navigation links.

La detección de encabezados IGNORA los `#` que aparecen dentro de bloques de
código cercados (``` o ~~~), para que un comentario de shell/python no se tome
por error como un capítulo. Además:
  --dry-run       lista los capítulos detectados sin escribir nada
  --check-anchor  compara los capítulos detectados con thesis/thesis.yaml
El split verifica siempre integridad round-trip: preámbulo + secciones deben
reconstruir el archivo original sin perder ni un carácter.
"""
import argparse
import re
import sys
from pathlib import Path


CHAPTERS_DIR = Path("thesis/chapters")
INDEX_PATH = Path("thesis/INDEX.md")
THESIS_YAML = Path("thesis/thesis.yaml")

FENCE_RE = re.compile(r"^(\s{0,3})(`{3,}|~{3,})")


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    return text


def find_sections(content: str, level: int) -> tuple[str, list[tuple[str, str]]]:
    """Devuelve (preámbulo, [(título, texto_sección)]).

    Recorre línea a línea llevando el estado de bloque de código cercado, y solo
    considera encabezado una línea `#{level} ` que esté FUERA de un cerco.
    Garantiza reconstrucción exacta del original (integridad round-trip).
    """
    hashes = "#" * level
    heading_re = re.compile(rf"^{re.escape(hashes)} (.+)$")

    lines = content.splitlines(keepends=True)
    in_fence = False
    fence_marker = ""  # el run de ` o ~ que abrió el cerco
    heading_idx: list[int] = []
    titles: list[str] = []

    for i, line in enumerate(lines):
        fence = FENCE_RE.match(line)
        if fence:
            marker = fence.group(2)
            if not in_fence:
                in_fence, fence_marker = True, marker
            elif marker[0] == fence_marker[0] and len(marker) >= len(fence_marker):
                in_fence, fence_marker = False, ""
            continue
        if in_fence:
            continue
        m = heading_re.match(line.rstrip("\n"))
        if m:
            heading_idx.append(i)
            titles.append(m.group(1).strip())

    if not heading_idx:
        return "".join(lines), []

    preamble = "".join(lines[: heading_idx[0]])
    sections: list[tuple[str, str]] = []
    for j, start in enumerate(heading_idx):
        end = heading_idx[j + 1] if j + 1 < len(heading_idx) else len(lines)
        sections.append((titles[j], "".join(lines[start:end])))

    # Integridad: preámbulo + secciones == original, sin pérdida.
    reconstructed = preamble + "".join(body for _, body in sections)
    if reconstructed != content:
        print(
            "ERROR de integridad: la partición no reconstruye el original. Aborta.",
            file=sys.stderr,
        )
        sys.exit(1)

    return preamble, sections


def build_chapters(sections: list[tuple[str, str]]) -> list[tuple[str, str, str]]:
    """(filename, title, body) por sección, con numeración NN_."""
    chapters = []
    for n, (title, body) in enumerate(sections, start=1):
        filename = f"{n:02d}_{slugify(title)}.md"
        chapters.append((filename, title, body.strip()))
    return chapters


def check_anchor(chapters: list[tuple[str, str, str]]) -> int:
    """Compara los archivos que se generarían con el registro de thesis.yaml."""
    try:
        import yaml
    except ModuleNotFoundError:
        print("(check-anchor omitido: falta PyYAML)", file=sys.stderr)
        return 0
    if not THESIS_YAML.exists():
        print(f"(check-anchor omitido: no existe {THESIS_YAML})", file=sys.stderr)
        return 0

    data = yaml.safe_load(THESIS_YAML.read_text(encoding="utf-8")) or {}
    declarados = [c.get("archivo") for c in data.get("capitulos", []) if isinstance(c, dict)]
    generados = [c[0] for c in chapters]

    problemas = 0
    if len(declarados) != len(generados):
        print(f"  ✗ Conteo: ancla declara {len(declarados)}, split detecta {len(generados)}")
        problemas += 1
    for gen, dec in zip(generados, declarados):
        if gen != dec:
            print(f"  ✗ Diverge: split '{gen}' vs ancla '{dec}'")
            problemas += 1
    if problemas == 0:
        print(f"  ✓ Coincide con thesis.yaml ({len(generados)} capítulos)")
    return problemas


def split_md(
    input_path: str,
    level: int = 1,
    dry_run: bool = False,
    check_anchor_flag: bool = False,
) -> None:
    content = Path(input_path).read_text(encoding="utf-8")
    preamble, sections = find_sections(content, level)

    if not sections:
        print(
            f"No se encontraron capítulos ('{'#' * level} ') fuera de bloques de código. "
            f"¿Usas otro nivel? Prueba --level {2 if level == 1 else 1}.",
            file=sys.stderr,
        )
        sys.exit(1)

    chapters = build_chapters(sections)

    # Vista previa: títulos detectados + conteo.
    print(f"Capítulos detectados ({len(chapters)}) con nivel {'#' * level}:")
    for i, (filename, title, _) in enumerate(chapters, start=1):
        print(f"  {i:02d}. {title}  →  {filename}")
    print("Integridad round-trip: ✓ (0 caracteres perdidos)")

    anchor_problems = 0
    if check_anchor_flag:
        print("Cruce con el ancla (thesis.yaml):")
        anchor_problems = check_anchor(chapters)

    if dry_run:
        print("\n[dry-run] No se escribió ningún archivo.")
        if check_anchor_flag and anchor_problems:
            sys.exit(1)
        return

    if check_anchor_flag and anchor_problems:
        print("\nAbortado: divergencia con el ancla. Reconcilia con thesis-agent.", file=sys.stderr)
        sys.exit(1)

    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)

    # Escribir capítulos con links de navegación.
    for i, (filename, title, body) in enumerate(chapters):
        prev_link = f"[← {chapters[i-1][1]}](../chapters/{chapters[i-1][0]})" if i > 0 else ""
        next_link = f"[{chapters[i+1][1]} →](../chapters/{chapters[i+1][0]})" if i < len(chapters) - 1 else ""
        index_link = "[INDEX](../INDEX.md)"

        nav_parts = [p for p in [prev_link, index_link, next_link] if p]
        nav = " | ".join(nav_parts)
        nav_block = f"\n\n---\n{nav}\n---\n\n"

        (CHAPTERS_DIR / filename).write_text(f"{nav_block}{body}{nav_block}", encoding="utf-8")

    # Escribir INDEX.md
    index_lines = ["# Índice de la Tesis\n"]
    if preamble.strip():
        index_lines.append(f"{preamble.strip()}\n\n---\n")
    index_lines.append("## Capítulos\n")
    for i, (filename, title, _) in enumerate(chapters):
        index_lines.append(f"{i+1}. [{title}](chapters/{filename})")

    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    INDEX_PATH.write_text("\n".join(index_lines) + "\n", encoding="utf-8")

    print(f"\n{len(chapters)} capítulos escritos en {CHAPTERS_DIR}/")
    print(f"Índice: {INDEX_PATH}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Split .md into chapter files")
    parser.add_argument("input", help="Input .md file to split")
    parser.add_argument(
        "--level", type=int, default=1, choices=[1, 2],
        help="Heading level to split on (1='# ', 2='## '). Default: 1",
    )
    parser.add_argument(
        "--dry-run", action="store_true",
        help="Lista los capítulos detectados sin escribir archivos",
    )
    parser.add_argument(
        "--check-anchor", action="store_true",
        help="Compara los capítulos detectados con thesis/thesis.yaml (aborta si divergen)",
    )
    args = parser.parse_args()
    split_md(args.input, level=args.level, dry_run=args.dry_run, check_anchor_flag=args.check_anchor)


if __name__ == "__main__":
    main()
