"""Zotero client using the local Better BibTeX API (Zotero must be running)."""
import argparse
import json
import os
import re
import sys
from pathlib import Path

import requests
from dotenv import load_dotenv

load_dotenv()

LOCAL_API = "http://localhost:23119/api"
BIBTEX_EXPORT_URL = "http://localhost:23119/better-bibtex/export/library"
BIB_PATH = Path("references/bibliography.bib")


def _local_request(path: str, params: dict | None = None) -> dict | list:
    headers = {}
    api_key = os.getenv("ZOTERO_API_KEY")
    if api_key:
        headers["Zotero-API-Key"] = api_key
    try:
        r = requests.get(f"{LOCAL_API}{path}", params=params, headers=headers, timeout=5)
        r.raise_for_status()
        return r.json()
    except requests.ConnectionError:
        print(
            "Zotero no está corriendo. Ábrelo y asegúrate de que el plugin Better BibTeX esté instalado.",
            file=sys.stderr,
        )
        sys.exit(1)


def search(query: str, limit: int = 10) -> list[dict]:
    """Search Zotero library. Returns list of items with citekey, title, authors, year."""
    # Better BibTeX search endpoint
    try:
        items = _local_request("/users/0/items", {"q": query, "limit": limit})
    except SystemExit:
        raise

    results = []
    for item in items if isinstance(items, list) else items.get("items", []):
        data = item.get("data", item)
        citekey = item.get("citekey") or data.get("extra", "")
        # Extract citekey from 'extra' field if present
        if "Citation Key:" in citekey:
            citekey = re.search(r"Citation Key:\s*(\S+)", citekey)
            citekey = citekey.group(1) if citekey else "?"
        creators = data.get("creators", [])
        authors = ", ".join(
            c.get("lastName", c.get("name", "?")) for c in creators[:3]
        )
        if len(creators) > 3:
            authors += " et al."
        results.append(
            {
                "citekey": citekey,
                "title": data.get("title", "?"),
                "authors": authors,
                "year": data.get("date", "?")[:4] if data.get("date") else "?",
                "item_type": data.get("itemType", "?"),
            }
        )
    return results


def export_bib(output: str | None = None) -> None:
    """Export entire library as BibTeX to references/bibliography.bib."""
    output_path = Path(output) if output else BIB_PATH
    output_path.parent.mkdir(parents=True, exist_ok=True)

    # Better BibTeX export endpoint (requires Better BibTeX plugin in Zotero)
    try:
        r = requests.get(
            BIBTEX_EXPORT_URL,
            params={"translator": "Better BibLaTeX"},
            timeout=30,
        )
        r.raise_for_status()
    except requests.ConnectionError:
        print("Zotero no está corriendo.", file=sys.stderr)
        sys.exit(1)

    output_path.write_text(r.text, encoding="utf-8")
    count = r.text.count("@")
    print(f"Exportado: {output_path} ({count} entradas)")


CITEKEY_CHARS_RE = re.compile(r"^[A-Za-z0-9_:.\-]+$")
CITATION_BRACKET_RE = re.compile(r"\[(@[^\]]*)\]")


def _extract_citekeys(text: str) -> list[str]:
    """Extrae TODOS los tokens `@citekey` dentro de `[...]`, incluso con
    sintaxis rota, para poder reportarlos (el regex anterior los ignoraba
    en silencio: perdía el segundo citekey en `[@a; @b]` y no detectaba
    `[@]` ni `[@clave con espacios]` como problema)."""
    keys = []
    for bracket in CITATION_BRACKET_RE.finditer(text):
        for part in bracket.group(1).split(";"):
            part = part.strip()
            if not part.startswith("@"):
                continue
            # el citekey termina en la primera COMA (lo siguiente es un
            # locator, p. ej. ", p. 42"); un espacio suelto sin coma antes
            # es sintaxis rota y debe quedar en el token para poder marcarlo.
            token = part[1:].split(",", 1)[0]
            keys.append(token)
    return keys


def verify(directory: str = "thesis/chapters") -> list[str]:
    """Find [@citekey] citations in .md files that are not in bibliography.bib."""
    if not BIB_PATH.exists():
        print(f"No se encontró {BIB_PATH}. Ejecuta export-bib primero.", file=sys.stderr)
        sys.exit(1)

    bib_text = BIB_PATH.read_text(encoding="utf-8")
    bib_keys = set(re.findall(r"@\w+\{(\S+),", bib_text))

    md_dir = Path(directory)
    if not md_dir.exists():
        print(f"Directorio no encontrado: {md_dir}", file=sys.stderr)
        sys.exit(1)

    missing: list[str] = []
    malformed: list[str] = []
    for md_file in sorted(md_dir.glob("*.md")):
        text = md_file.read_text(encoding="utf-8")
        for key in _extract_citekeys(text):
            if not CITEKEY_CHARS_RE.match(key):
                malformed.append(f"{md_file.name}: [@{key}] — formato de citekey inválido")
            elif key not in bib_keys:
                missing.append(f"{md_file.name}: [@{key}]")

    if malformed:
        print(f"\n{len(malformed)} citekey(s) con formato inválido:")
        for m in malformed:
            print(f"  {m}")
    if missing:
        print(f"\n{len(missing)} citas no encontradas en bibliography.bib:")
        for m in missing:
            print(f"  {m}")
    if not malformed and not missing:
        print("Todas las citas verificadas — ninguna faltante.")

    if malformed:
        print(
            "\nAbortado: hay citekeys con formato inválido. Corrige la sintaxis [@citekey] antes de continuar.",
            file=sys.stderr,
        )
        sys.exit(1)

    return missing


def main() -> None:
    parser = argparse.ArgumentParser(description="Zotero client")
    sub = parser.add_subparsers(dest="cmd", required=True)

    s = sub.add_parser("search", help="Search Zotero library")
    s.add_argument("query", help="Search query")
    s.add_argument("--limit", type=int, default=10)

    e = sub.add_parser("export-bib", help="Export library to .bib")
    e.add_argument("--output", help="Output path (default: references/bibliography.bib)")

    v = sub.add_parser("verify", help="Verify citations in .md files")
    v.add_argument("--dir", default="thesis/chapters", help="Directory with .md files")

    args = parser.parse_args()

    if args.cmd == "search":
        results = search(args.query, args.limit)
        if not results:
            print("Sin resultados.")
            return
        for r in results:
            print(f"\n[@{r['citekey']}] {r['title']}")
            print(f"  {r['authors']} ({r['year']}) — {r['item_type']}")
    elif args.cmd == "export-bib":
        export_bib(args.output)
    elif args.cmd == "verify":
        verify(args.dir)


if __name__ == "__main__":
    main()
