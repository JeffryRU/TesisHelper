"""Split a single .md file into chapter files with navigation links."""
import argparse
import re
import sys
from pathlib import Path


CHAPTERS_DIR = Path("thesis/chapters")
INDEX_PATH = Path("thesis/INDEX.md")


def slugify(text: str) -> str:
    text = text.lower().strip()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_]+", "-", text)
    return text


def split_md(input_path: str, level: int = 1) -> None:
    content = Path(input_path).read_text(encoding="utf-8")
    hashes = "#" * level
    # Split on lines that start with the specified heading level
    raw_sections = re.split(rf"(?=^{re.escape(hashes)} )", content, flags=re.MULTILINE)

    chapters: list[tuple[str, str, str]] = []  # (filename, title, content)
    preamble = ""

    heading_re = re.compile(rf"^{re.escape(hashes)} (.+)")
    for section in raw_sections:
        section = section.strip()
        if not section:
            continue
        match = heading_re.match(section)
        if not match:
            preamble = section
            continue
        title = match.group(1).strip()
        num = len(chapters) + 1
        filename = f"{num:02d}_{slugify(title)}.md"
        chapters.append((filename, title, section))

    if not chapters:
        print("No se encontraron capítulos (headings '## '). Verifica el documento.", file=sys.stderr)
        sys.exit(1)

    CHAPTERS_DIR.mkdir(parents=True, exist_ok=True)

    # Write chapter files with nav links
    for i, (filename, title, body) in enumerate(chapters):
        prev_link = f"[← {chapters[i-1][1]}](../chapters/{chapters[i-1][0]})" if i > 0 else ""
        next_link = f"[{chapters[i+1][1]} →](../chapters/{chapters[i+1][0]})" if i < len(chapters) - 1 else ""
        index_link = "[INDEX](../INDEX.md)"

        nav_parts = [p for p in [prev_link, index_link, next_link] if p]
        nav = " | ".join(nav_parts)
        nav_block = f"\n\n---\n{nav}\n---\n\n"

        chapter_content = f"{nav_block}{body}{nav_block}"
        (CHAPTERS_DIR / filename).write_text(chapter_content, encoding="utf-8")
        print(f"  Capítulo {i+1:02d}: {filename}")

    # Write INDEX.md
    index_lines = ["# Índice de la Tesis\n"]
    if preamble:
        index_lines.append(f"{preamble}\n\n---\n")
    index_lines.append("## Capítulos\n")
    for i, (filename, title, _) in enumerate(chapters):
        index_lines.append(f"{i+1}. [{title}](chapters/{filename})")

    INDEX_PATH.parent.mkdir(parents=True, exist_ok=True)
    INDEX_PATH.write_text("\n".join(index_lines) + "\n", encoding="utf-8")

    print(f"\n{len(chapters)} capítulos generados en {CHAPTERS_DIR}/")
    print(f"Índice: {INDEX_PATH}")


def main() -> None:
    parser = argparse.ArgumentParser(description="Split .md into chapter files")
    parser.add_argument("input", help="Input .md file to split")
    parser.add_argument(
        "--level", type=int, default=1, choices=[1, 2],
        help="Heading level to split on (1='# ', 2='## '). Default: 1",
    )
    args = parser.parse_args()
    split_md(args.input, level=args.level)


if __name__ == "__main__":
    main()
