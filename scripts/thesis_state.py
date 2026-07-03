"""Documento de la verdad de la tesis: leer, validar (schema + drift) y versionar.

Este script es el ÚNICO camino para escribir/validar `thesis/thesis.yaml`.
La validación es DETERMINISTA (no depende de ningún LLM): comprueba estructura
y compara el ancla contra el estado real del repo. El orquestador la corre como
"portero" después de cada operación de un subagente.

Comandos:
  show      — imprime un resumen legible del ancla
  validate  — valida estructura + drift (capítulos declarados vs reales). exit!=0 si falla
  bump      — sube `version`, actualiza `updated` y agrega una entrada a CHANGELOG.json
"""
import argparse
import json
import re
import sys
from datetime import date
from pathlib import Path

import yaml

THESIS_YAML = Path("thesis/thesis.yaml")
CHAPTERS_DIR = Path("thesis/chapters")
INDEX_PATH = Path("thesis/INDEX.md")
CHANGELOG = Path("CHANGELOG.json")

# Campos obligatorios de nivel superior y su tipo esperado.
REQUIRED_TOP = {
    "schema_version": int,
    "version": int,
    "updated": str,
    "meta": dict,
    "pregunta_investigacion": str,
    "objetivo_general": str,
    "objetivos_especificos": dict,
    "hipotesis": dict,
    "variables": dict,
    "metodologia": dict,
    "glosario": dict,
    "capitulos": list,
}
REQUIRED_META = ["universidad", "anio", "asignatura", "idioma"]


def load() -> dict:
    if not THESIS_YAML.exists():
        print(f"No existe {THESIS_YAML}.", file=sys.stderr)
        sys.exit(1)
    with THESIS_YAML.open(encoding="utf-8") as f:
        data = yaml.safe_load(f)
    if not isinstance(data, dict):
        print(f"{THESIS_YAML} no es un mapping YAML válido.", file=sys.stderr)
        sys.exit(1)
    return data


def validate(data: dict | None = None) -> list[str]:
    """Devuelve lista de errores. Vacía = ancla consistente."""
    data = data if data is not None else load()
    errors: list[str] = []

    # 1. Estructura / schema mínimo
    for key, typ in REQUIRED_TOP.items():
        if key not in data:
            errors.append(f"Falta el campo obligatorio '{key}'.")
        elif not isinstance(data[key], typ):
            errors.append(f"'{key}' debería ser {typ.__name__}, es {type(data[key]).__name__}.")

    meta = data.get("meta", {})
    if isinstance(meta, dict):
        for k in REQUIRED_META:
            if not meta.get(k):
                errors.append(f"meta.{k} vacío o ausente.")

    # 2. Drift: capítulos declarados vs archivos reales en thesis/chapters/
    capitulos = data.get("capitulos", [])
    if isinstance(capitulos, list):
        declarados = {c.get("archivo") for c in capitulos if isinstance(c, dict)}
        if None in declarados:
            errors.append("Hay entradas en 'capitulos' sin campo 'archivo'.")
            declarados.discard(None)
        reales = {p.name for p in CHAPTERS_DIR.glob("*.md")} if CHAPTERS_DIR.exists() else set()

        faltan = declarados - reales
        sobran = reales - declarados
        for f in sorted(faltan):
            errors.append(f"Capítulo declarado en el ancla pero ausente en {CHAPTERS_DIR}/: {f}")
        for f in sorted(sobran):
            errors.append(f"Capítulo en {CHAPTERS_DIR}/ no registrado en el ancla: {f}")

    # 3. Contrato de archivo: numeración NN_ correcta y secuencial (1..N sin huecos/duplicados)
    if isinstance(capitulos, list):
        entries = [c for c in capitulos if isinstance(c, dict) and c.get("archivo")]
        seen_n: list[int] = []
        for c in entries:
            n = c.get("n")
            archivo = c.get("archivo", "")
            if not isinstance(n, int):
                errors.append(f"Capítulo '{archivo}' sin campo 'n' entero.")
                continue
            expected_prefix = f"{n:02d}_"
            if not archivo.startswith(expected_prefix):
                errors.append(f"'{archivo}' debería empezar con '{expected_prefix}' (numeración NN_ con cero, según n={n}).")
            if not archivo.endswith(".md"):
                errors.append(f"'{archivo}' debería terminar en .md.")
            seen_n.append(n)
        if seen_n and sorted(seen_n) != list(range(1, len(seen_n) + 1)):
            errors.append(f"Numeración de capítulos no es secuencial 1..N sin huecos/duplicados: {sorted(seen_n)}")

    # 4. Esquema de INDEX.md (si existe): debe listar cada capítulo declarado
    if INDEX_PATH.exists() and isinstance(capitulos, list):
        index_text = INDEX_PATH.read_text(encoding="utf-8")
        if "## Capítulos" not in index_text:
            errors.append(f"{INDEX_PATH} no tiene la sección '## Capítulos'.")
        for c in capitulos:
            archivo = c.get("archivo") if isinstance(c, dict) else None
            if archivo and f"chapters/{archivo})" not in index_text:
                errors.append(f"{INDEX_PATH} no referencia el capítulo '{archivo}'.")

    # 5. Coherencia interna: 1 objetivo específico por pregunta específica (si existen ambos)
    pe = data.get("preguntas_especificas")
    oe = data.get("objetivos_especificos")
    if isinstance(pe, dict) and isinstance(oe, dict) and len(pe) != len(oe):
        errors.append(f"Nº de preguntas específicas ({len(pe)}) ≠ nº de objetivos específicos ({len(oe)}).")

    return errors


def cmd_validate() -> None:
    errors = validate()
    if errors:
        print(f"✗ Ancla INCONSISTENTE ({len(errors)} problema(s)):", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        sys.exit(1)
    data = load()
    print(f"✓ Ancla consistente (version {data.get('version')}, {len(data.get('capitulos', []))} capítulos).")


def cmd_show() -> None:
    data = load()
    meta = data.get("meta", {})
    print(f"# Tesis (ancla version {data.get('version')}, actualizado {data.get('updated')})")
    print(f"Título: {meta.get('titulo')}")
    print(f"Universidad: {meta.get('universidad')} — {meta.get('anio')}")
    print(f"Objetivo general: {data.get('objetivo_general')}")
    oe = data.get("objetivos_especificos", {})
    if isinstance(oe, dict):
        print("Objetivos específicos:")
        for k, v in oe.items():
            print(f"  {k}: {v}")
    pend = data.get("pendientes", [])
    if pend:
        print("Pendientes:")
        for p in pend:
            print(f"  - {p}")


def cmd_bump(summary: str, agent: str) -> None:
    # No versionar un ancla inconsistente.
    errors = validate()
    if errors:
        print("No se puede versionar: el ancla es inconsistente. Corre `validate`.", file=sys.stderr)
        for e in errors:
            print(f"  - {e}", file=sys.stderr)
        sys.exit(1)

    data = load()
    new_version = int(data.get("version", 0)) + 1
    today = str(date.today())

    text = THESIS_YAML.read_text(encoding="utf-8")
    # Reemplazo puntual de las líneas `version:` y `updated:` (preserva comentarios/orden)
    text = re.sub(r"(?m)^version:\s*\d+\s*$", f"version: {new_version}", text, count=1)
    text = re.sub(r'(?m)^updated:\s*.*$', f'updated: "{today}"', text, count=1)
    THESIS_YAML.write_text(text, encoding="utf-8")

    # Entrada en CHANGELOG.json
    entries = json.loads(CHANGELOG.read_text(encoding="utf-8")) if CHANGELOG.exists() else []
    entries.append({
        "date": today,
        "action": "anchor",
        "agent": agent,
        "summary": f"thesis.yaml v{new_version}: {summary}",
    })
    CHANGELOG.write_text(json.dumps(entries, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(f"✓ Ancla versionada: v{data.get('version')} → v{new_version}. CHANGELOG actualizado.")


def main() -> None:
    parser = argparse.ArgumentParser(description="Documento de la verdad de la tesis")
    sub = parser.add_subparsers(dest="cmd", required=True)

    sub.add_parser("show", help="Resumen legible del ancla")
    sub.add_parser("validate", help="Valida estructura + drift (exit!=0 si falla)")

    b = sub.add_parser("bump", help="Sube version + entrada en CHANGELOG")
    b.add_argument("--summary", required=True, help="Qué cambió en el ancla")
    b.add_argument("--agent", default="thesis-agent", help="Agente que hizo el cambio")

    args = parser.parse_args()
    if args.cmd == "show":
        cmd_show()
    elif args.cmd == "validate":
        cmd_validate()
    elif args.cmd == "bump":
        cmd_bump(args.summary, args.agent)


if __name__ == "__main__":
    main()
