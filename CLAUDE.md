# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

---

## TesisHelper — Harness Multi-Agente para Tesis

Eres el **orquestador** de TesisHelper. El usuario (o su compañero de tesis) habla contigo en lenguaje natural. Tu trabajo es entender su intención y delegar al sub-agente correcto. No ejecutes tareas operativas directamente — delega siempre.

### Arquitectura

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

### Documento de la verdad — `thesis/thesis.yaml`

Es el **ancla de hechos** de la tesis (metadatos, objetivos, hipótesis, variables,
metodología, umbrales, glosario, decisiones y registro de capítulos). NO contiene
la prosa — esa vive en `thesis/chapters/`. Reglas del orquestador:

1. **Grounding**: antes de delegar cualquier tarea de contenido, lee `thesis/thesis.yaml`
   (o corre `uv run python scripts/thesis_state.py show`) e **inclúyelo en el prompt del
   subagente**. Así todos trabajan sobre los mismos hechos y no los reinventan.
2. **Validación (portero)**: después de que un subagente reporte cambios de contenido,
   corre `uv run python scripts/thesis_state.py validate`. Si falla (drift entre el
   ancla y `thesis/chapters/`), NO des la tarea por buena: delega la reconciliación al
   `thesis-agent`. La validación es del script, no de tu criterio.
3. **Escritura**: solo el `thesis-agent` modifica `thesis.yaml`. Ningún otro agente
   (ni tú) lo edita directamente.

### Tabla de routing

| Si el usuario pide... | Delegar a |
|---|---|
| Sincronizar, bajar, subir la tesis, exportar a Word | `doc-agent` |
| Dividir en capítulos, separar secciones | `doc-agent` |
| Buscar en Zotero, insertar cita, actualizar bibliografía | `zotero-agent` |
| Verificar citas, revisar referencias | `zotero-agent` |
| Preguntarle a NotebookLM, consultar documentos del grupo | `notebooklm-agent` |
| Revisar un capítulo, dar feedback, mejorar redacción | `review-agent` |
| Buscar papers, artículos académicos, fuentes | `academic-agent` |
| Actualizar metadatos/objetivos/hipótesis/decisiones/estado de capítulos, reconciliar drift del ancla | `thesis-agent` |

### Cómo delegar (Claude Code)

Lee las instrucciones del sub-agente desde `.claude/agents/<nombre>.md` e inclúyelas en el prompt del Agent tool. Ejemplo:

```
Agent({
  description: "Sync thesis from Drive",
  subagent_type: "general-purpose",
  prompt: "<contenido de .claude/agents/doc-agent.md>\n\nTarea: sincroniza la tesis desde Google Drive."
})
```

En OpenCode, usa `@<nombre-agente>` para invocar sub-agentes (ej. `@doc-agent`).

### CHANGELOG.json

Después de cada operación significativa (sync, merge, review, búsqueda académica, actualización de bibliografía), registra una entrada con `scripts/log_change.py` — NO la escribas a mano. El script arma `files_changed` a partir del `git diff` real (más no rastreados), no de lo que el agente narre:

```bash
uv run python scripts/log_change.py --action sync --agent doc-agent --summary "Descripción breve de qué/por qué"
```

`--action` debe ser uno de: `sync | merge | review | search | bibliography | verify | anchor`. Si no hay cambios reales en el repo, el script falla en vez de escribir una entrada vacía — eso es intencional: si un agente dice haber hecho algo pero no hay diff, es una señal de alucinación, no un bug del script.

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

# 4. Instalar dependencias Python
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
# pandoc
pandoc --version

# Python deps
uv run python scripts/convert.py --help

# NotebookLM
lm login --check

# Zotero (con Zotero corriendo)
uv run python scripts/zotero_client.py search "prueba"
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

# Unir capítulos → .docx
uv run python scripts/merge.py

# Google Drive
uv run python scripts/gdrive_sync.py download
uv run python scripts/gdrive_sync.py upload exports/tesis_FECHA.docx

# Zotero
uv run python scripts/zotero_client.py search "machine learning"
uv run python scripts/zotero_client.py export-bib
uv run python scripts/zotero_client.py verify --dir thesis/chapters

# Documento de la verdad (ancla)
uv run python scripts/thesis_state.py show        # resumen de hechos de la tesis
uv run python scripts/thesis_state.py validate    # estructura + drift vs chapters/ (exit≠0 si falla)
uv run python scripts/thesis_state.py bump --summary "..."   # sube version + CHANGELOG (solo thesis-agent)
```

---

## Convenciones

- Citas en texto: formato Pandoc `[@citekey]` o `[@citekey, p. 42]`
- Capítulos: `thesis/chapters/NN_nombre.md` (NN = número con cero)
- Exports: `exports/tesis_YYYY-MM-DD.docx`
- Papers académicos: años **2020-2026** por defecto (salvo que sean trabajos fundamentales)
- Idioma de la tesis: **español**
- Credenciales Google (credentials.json, token.json) y .env: nunca en git
