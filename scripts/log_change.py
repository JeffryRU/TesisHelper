"""Genera una entrada de CHANGELOG.json a partir de los archivos REALMENTE
tocados en el repo (git diff + no rastreados), no de lo que el agente narre.

El campo `summary` sigue siendo texto libre (el "por qué" no lo infiere un
script), pero la entrada también registra `files_changed` con la lista real,
así una discrepancia entre lo dicho y lo hecho queda visible en el propio
registro en vez de depender de la memoria del agente.
"""
import argparse
import json
import subprocess
import sys
from datetime import date
from pathlib import Path

CHANGELOG = Path("CHANGELOG.json")
VALID_ACTIONS = {"sync", "merge", "review", "search", "bibliography", "verify", "anchor"}


def changed_files() -> list[str]:
    modified = subprocess.run(
        ["git", "diff", "--name-only", "HEAD"],
        capture_output=True, text=True, check=True,
    ).stdout.splitlines()
    untracked = subprocess.run(
        ["git", "ls-files", "--others", "--exclude-standard"],
        capture_output=True, text=True, check=True,
    ).stdout.splitlines()
    return sorted(set(modified) | set(untracked))


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Registra una entrada en CHANGELOG.json a partir del diff real del repo"
    )
    parser.add_argument("--action", required=True, choices=sorted(VALID_ACTIONS))
    parser.add_argument("--agent", required=True, help="Agente que hizo el cambio")
    parser.add_argument("--summary", required=True, help="Descripción breve del qué/por qué")
    args = parser.parse_args()

    files = changed_files()
    if not files:
        print(
            "No se detectaron archivos tocados (git diff/untracked vacío). "
            "¿Ya se hizo commit, o no hubo cambios reales?",
            file=sys.stderr,
        )
        sys.exit(1)

    entries = json.loads(CHANGELOG.read_text(encoding="utf-8")) if CHANGELOG.exists() else []
    entries.append({
        "date": str(date.today()),
        "action": args.action,
        "agent": args.agent,
        "summary": args.summary,
        "files_changed": files,
    })
    CHANGELOG.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"✓ CHANGELOG.json actualizado ({len(files)} archivo(s) tocado(s)):")
    for f in files:
        print(f"  - {f}")


if __name__ == "__main__":
    main()
