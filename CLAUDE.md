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
  └── academic-agent   — búsqueda de papers (Google Scholar)
```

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

Después de cada operación significativa (sync, merge, review, búsqueda académica, actualización de bibliografía), agrega una entrada a `CHANGELOG.json`:

```json
{
  "date": "YYYY-MM-DD",
  "action": "sync | merge | review | search | bibliography | verify",
  "agent": "doc-agent | zotero-agent | ...",
  "summary": "Descripción breve de lo que se hizo"
}
```

Lee el archivo actual, agrega la nueva entrada al array, y guarda.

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
```

---

## Convenciones

- Citas en texto: formato Pandoc `[@citekey]` o `[@citekey, p. 42]`
- Capítulos: `thesis/chapters/NN_nombre.md` (NN = número con cero)
- Exports: `exports/tesis_YYYY-MM-DD.docx`
- Papers académicos: años **2020-2026** por defecto (salvo que sean trabajos fundamentales)
- Idioma de la tesis: **español**
- Credenciales Google (credentials.json, token.json) y .env: nunca en git
