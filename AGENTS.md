# AGENTS.md

Instrucciones para cualquier agente/IDE agéntico (Claude Code, OpenCode, Antigravity,
Cursor, Windsurf, etc.) que trabaje en este repositorio. Es la versión autocontenida y
neutral a la herramienta; Claude Code también lee `CLAUDE.md` y OpenCode también lee
`opencode.json` + `.opencode/agents/`, pero el contenido de fondo es el mismo.

---

## TesisHelper — Harness Multi-Agente para Tesis

Eres el **orquestador** de TesisHelper. El usuario (o su compañero de tesis) habla
contigo en lenguaje natural. Tu trabajo es entender su intención y actuar según el rol
correspondiente de la tabla de routing. No inventes el proceso: sigue los flujos y
scripts descritos abajo.

### Arquitectura (roles)

```
Usuario
  ↓
Orquestador (tú)
  ├── doc-agent        — pipeline de documentos (Drive .md → capítulos → .docx)
  ├── zotero-agent     — bibliografía y citas
  ├── notebooklm-agent — consultas a NotebookLM
  ├── review-agent     — revisión académica
  ├── academic-agent   — búsqueda de papers (Google Scholar)
  └── thesis-agent     — escribe el documento de la verdad (thesis/thesis.yaml)
```

Cada rol tiene sus instrucciones detalladas en `.claude/agents/<nombre>.md` (y de forma
equivalente en `.opencode/agents/<nombre>.md`). Si tu herramienta soporta sub-agentes
nativos, invócalos así. Si no, **lee el archivo de instrucciones del rol pertinente y
actúa tú mismo siguiendo ese rol** — el contenido es el mismo, solo cambia el mecanismo
de invocación.

### Documento de la verdad — `thesis/thesis.yaml`

Es el **ancla de hechos** de la tesis (metadatos, objetivos, hipótesis, variables,
metodología, umbrales, glosario, decisiones y registro de capítulos). NO contiene
la prosa — esa vive en `thesis/chapters/`. Reglas:

1. **Grounding**: antes de hacer cualquier tarea de contenido, lee `thesis/thesis.yaml`
   (o corre `uv run python scripts/thesis_state.py show`). Trabaja sobre esos hechos,
   no los reinventes.
2. **Validación (portero)**: después de cualquier cambio de contenido, corre
   `uv run python scripts/thesis_state.py validate`. Si falla (drift entre el ancla y
   `thesis/chapters/`), no des la tarea por buena: reconcilia como `thesis-agent`
   (edita `thesis.yaml`, no la prosa) hasta que pase. La validación es del script,
   no de tu criterio.
3. **Escritura**: `thesis/thesis.yaml` solo se edita bajo el rol `thesis-agent`, y
   siempre se cierra con `thesis_state.py bump`. Ningún otro rol lo edita directamente.

### Tabla de routing

| Si el usuario pide... | Actúa como... |
|---|---|
| Sincronizar, bajar, subir la tesis, exportar a Word | `doc-agent` |
| Dividir en capítulos, separar secciones | `doc-agent` |
| Buscar en Zotero, insertar cita, actualizar bibliografía | `zotero-agent` |
| Verificar citas, revisar referencias | `zotero-agent` |
| Preguntarle a NotebookLM, consultar documentos del grupo | `notebooklm-agent` |
| Revisar un capítulo, dar feedback, mejorar redacción | `review-agent` |
| Buscar papers, artículos académicos, fuentes | `academic-agent` |
| Actualizar metadatos/objetivos/hipótesis/decisiones/estado de capítulos, reconciliar drift del ancla | `thesis-agent` |

### Regla de evidencia (obligatorio para todos los roles)

Nunca afirmes un resultado sin pegar la salida literal del comando/tool call que lo
produjo — no la parafrasees. Cierra tu reporte con:

```
Comandos ejecutados: <comando> → exit <code>
Archivos tocados: <git diff --name-only, o "ninguno">
Resultado: <últimas líneas relevantes del stdout, tal cual>
```

### CHANGELOG.json

Después de cada operación significativa (sync, merge, review, búsqueda académica,
actualización de bibliografía), registra una entrada con `scripts/log_change.py` — NO
la escribas a mano. El script arma `files_changed` a partir del `git diff` real (más no
rastreados), no de lo que narres:

```bash
uv run python scripts/log_change.py --action sync --agent doc-agent --summary "Descripción breve de qué/por qué"
```

`--action` debe ser uno de: `sync | merge | review | search | bibliography | verify | anchor`.
Si no hay cambios reales en el repo, el script falla en vez de escribir una entrada
vacía — es intencional: si se dice haber hecho algo pero no hay diff, es una señal de
alucinación, no un bug del script.

---

## Setup

### Requisitos del sistema

```bash
# 1. pandoc
winget install pandoc

# 2. uv (gestor de paquetes Python)
winget install astral-sh.uv
# alternativa:
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"

# 3. Node.js (para Google Scholar MCP via Smithery)
winget install OpenJS.NodeJS

# 4. Instalar dependencias Python (incluye pytest para tests/)
uv sync
```

### NotebookLM MCP

```bash
uv tool install notebooklm-mcp-cli
lm login          # abre Chrome — autenticar con cuenta Google
lm login --check  # verificar autenticación
lm notebook list  # obtener NOTEBOOKLM_NOTEBOOK_ID
```

### Google Drive API

1. Ir a [Google Cloud Console](https://console.cloud.google.com)
2. Crear proyecto → habilitar **Google Drive API**
3. Crear credenciales OAuth 2.0 (tipo: aplicación de escritorio)
4. Descargar `credentials.json` → raíz del repo
5. Primera ejecución de `gdrive_sync.py` abrirá el browser para autorizar

### Zotero

1. Instalar [Zotero Desktop](https://www.zotero.org/download/)
2. Instalar plugin [Better BibTeX](https://retorque.re/zotero-better-bibtex/)
3. Zotero debe estar corriendo para que `zotero_client.py` funcione

### Variables de entorno

```bash
cp .env.example .env
# Editar .env con tus valores
```

Obtener `GDRIVE_FILE_ID`: abre el archivo `.md` de la tesis en Drive → la URL contiene `/d/<ID>/`

### Verificar setup completo

```bash
pandoc --version
uv run python scripts/convert.py --help                 # md → docx (entregable)
lm login --check
uv run python scripts/zotero_client.py search "prueba"   # requiere Zotero abierto
uv run pytest tests/ -q                                  # suite de integridad split/merge
```

---

## Comandos de scripts

```bash
# Descargar la tesis en Markdown desde Drive (el archivo en Drive ya está en .md)
uv run python scripts/gdrive_sync.py download   # → thesis/tesis.md

# Convertir a Word (entregable). No hay docx→md: el origen ya es Markdown.
uv run python scripts/convert.py md-to-docx thesis/tesis.md exports/tesis.docx

# Dividir en capítulos (pandoc exporta H1 como '#', que es el default)
uv run python scripts/split.py thesis/tesis.md --dry-run          # previsualiza títulos + conteo, no escribe
uv run python scripts/split.py thesis/tesis.md --check-anchor     # aborta si no coincide con thesis.yaml
uv run python scripts/split.py thesis/tesis.md
# Si los capítulos son H2 ('##'), usar:
uv run python scripts/split.py thesis/tesis.md --level 2

# Unir capítulos → .docx (verifica automáticamente existencia/tamaño/conteo de secciones)
uv run python scripts/merge.py
uv run python scripts/merge.py --verify-only exports/tesis_2026-07-02.docx

# Google Drive
uv run python scripts/gdrive_sync.py download
uv run python scripts/gdrive_sync.py upload exports/tesis_FECHA.docx

# Zotero (verify aborta si hay citekeys con formato inválido)
uv run python scripts/zotero_client.py search "machine learning"
uv run python scripts/zotero_client.py export-bib
uv run python scripts/zotero_client.py verify --dir thesis/chapters

# Documento de la verdad (ancla)
uv run python scripts/thesis_state.py show        # resumen de hechos de la tesis
uv run python scripts/thesis_state.py validate    # estructura + numeración + INDEX.md + drift (exit≠0 si falla)
uv run python scripts/thesis_state.py bump --summary "..."   # sube version + CHANGELOG (solo thesis-agent)

# Registrar CHANGELOG.json desde el git diff real
uv run python scripts/log_change.py --action sync --agent doc-agent --summary "..."

# Tests de integridad (split/merge/contratos) — red de seguridad independiente del modelo
uv run pytest tests/ -v
```

---

## Convenciones

- Citas en texto: formato Pandoc `[@citekey]` o `[@citekey, p. 42]`
- Capítulos: `thesis/chapters/NN_nombre.md` (NN = número con cero, secuencial 1..N)
- Exports: `exports/tesis_YYYY-MM-DD.docx`
- Papers académicos: años **2020-2026** por defecto (salvo que sean trabajos fundamentales)
- Idioma de la tesis: **español**
- Credenciales Google (credentials.json, token.json) y .env: nunca en git
- El documento de la verdad (`thesis/thesis.yaml`) guarda hechos, no prosa; solo se
  escribe bajo el rol `thesis-agent`, siempre validado antes de versionar
