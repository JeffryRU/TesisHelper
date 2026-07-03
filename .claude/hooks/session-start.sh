#!/bin/bash
set -euo pipefail

# Solo relevante en Claude Code on the web (contenedor remoto efímero)
if [ "${CLAUDE_CODE_REMOTE:-}" != "true" ]; then
  exit 0
fi

cd "$CLAUDE_PROJECT_DIR"

# pandoc es necesario para convert.py / merge.py y para los tests de
# integridad split→merge (se salta ese test si falta, pero mejor tenerlo).
if ! command -v pandoc >/dev/null 2>&1; then
  apt-get update -qq
  apt-get install -y -qq pandoc
fi

# Dependencias Python (incluye pytest)
uv sync --quiet

# Verificación rápida: si un cambio rompió el pipeline split/merge, se ve
# aquí mismo al arrancar la sesión, sin importar qué agente/modelo lo causó.
set +e
uv run pytest tests/ -q
TEST_EXIT=$?
set -e

if [ "$TEST_EXIT" -ne 0 ]; then
  echo "ADVERTENCIA: los tests de tests/ (split/merge) fallaron (exit $TEST_EXIT). Revisa antes de confiar en el pipeline." >&2
fi

exit 0
