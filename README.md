# TesisHelper

Harness multi-agente para gestión, edición y verificación de tesis académica. Compatible con **Claude Code** y **OpenCode**.

## Arquitectura

```
Usuario (lenguaje natural)
  ↓
Orquestador (Claude Code / OpenCode)
  ├── doc-agent        — descarga .md de Drive, split, merge → .docx
  ├── zotero-agent     — bibliografía, citas, verificación
  ├── notebooklm-agent — consultas a NotebookLM
  ├── review-agent     — revisión académica en español
  ├── academic-agent   — búsqueda de papers (Google Scholar, 2020-2026)
  └── thesis-agent     — escribe el documento de la verdad (thesis/thesis.yaml)
```

### Documento de la verdad — `thesis/thesis.yaml`

Un **ancla de hechos** de la tesis (metadatos, objetivos, hipótesis, variables,
metodología, umbrales, glosario, decisiones y registro de capítulos). No contiene la
prosa — esa vive en `thesis/chapters/`. Sirve para que **cualquier agente LLM trabaje
sobre los mismos hechos** en vez de reinventarlos:

- **Grounding**: el orquestador inyecta el ancla en cada subagente antes de delegar.
- **Validación determinista**: `thesis_state.py validate` comprueba estructura + *drift*
  (que el ancla siga coincidiendo con los capítulos reales). Lo corre el orquestador como
  portero tras cada operación de contenido — la consistencia la mide el script, no un modelo.
- **Escritura controlada**: solo el `thesis-agent` modifica `thesis.yaml`, vía el script,
  que además versiona (`bump`) y registra el cambio en `CHANGELOG.json`.

El orquestador recibe mensajes en lenguaje natural, identifica la intención y delega al sub-agente correcto. Los sub-agentes no interactúan entre sí directamente — todo pasa por el orquestador.

### Sin modelo fijado

Los agentes de OpenCode NO fijan `model:` en su frontmatter — heredan el modelo que el
usuario tenga configurado en su sesión. La lógica que garantiza exactitud (validación de
`thesis_state.py`, verificación de `merge.py`, contratos de `zotero_client.py`, tests)
vive en scripts deterministas, no en el prompt, así que el harness es igual de confiable
sin importar qué LLM lo opere.

### Tests y hook de arranque

`tests/test_split_merge.py` (pytest) verifica que `split.py` ignore `#` dentro de bloques
de código, que la partición reconstruya el original sin pérdida, que el cruce con el
ancla detecte drift, y que `split → merge` no pierda ni duplique secciones. Es la red de
seguridad independiente del modelo: si un cambio rompe el pipeline, esto falla sin
importar qué agente/LLM lo causó.

```bash
uv run pytest tests/ -v
```

En Claude Code on the web, `.claude/hooks/session-start.sh` corre automáticamente al
iniciar una sesión: instala `pandoc` si falta, sincroniza dependencias (`uv sync`) y
ejecuta esta suite como chequeo rápido de salud del pipeline.

## Requisitos

| Herramienta | Instalación |
|---|---|
| Python ≥ 3.10 | [python.org](https://python.org) |
| uv | `winget install astral-sh.uv` |
| pandoc | `winget install pandoc` |
| Node.js | `winget install OpenJS.NodeJS` |
| Zotero Desktop | [zotero.org/download](https://www.zotero.org/download/) |
| Better BibTeX (plugin Zotero) | [retorque.re/zotero-better-bibtex](https://retorque.re/zotero-better-bibtex/) |

## Setup

### 1. Dependencias Python

```bash
uv sync
```

### 2. Variables de entorno

```bash
cp .env.example .env
```

Editar `.env`:

```
GDRIVE_FILE_ID=           # ID del archivo .md en Drive (de la URL: /d/<ID>/)
GDRIVE_FOLDER_ID=         # Carpeta destino para subir exports
NOTEBOOKLM_NOTEBOOK_ID=   # de: lm notebook list
```

### 3. Google Drive API

1. [Google Cloud Console](https://console.cloud.google.com) → crear proyecto
2. Habilitar **Google Drive API**
3. Crear credenciales **OAuth 2.0** (tipo: aplicación de escritorio)
4. Descargar `credentials.json` → raíz del repo
5. Primera ejecución de `gdrive_sync.py` abrirá el browser para autorizar; genera `token.json` automáticamente

### 4. NotebookLM MCP

```bash
uv tool install notebooklm-mcp-cli
lm login          # abre Chrome — autenticar con cuenta Google (solo una vez)
lm login --check  # verificar
lm notebook list  # copiar el ID al .env
```

### 5. Zotero

Abrir Zotero Desktop con el plugin Better BibTeX instalado. Debe estar corriendo cuando se use `zotero-agent`.

### Verificar setup

```bash
pandoc --version
uv run python scripts/convert.py --help                  # md → docx (entregable)
lm login --check
uv run python scripts/zotero_client.py search "prueba"   # requiere Zotero abierto
```

---

## Uso

### Con Claude Code

Hablar directamente en lenguaje natural. El orquestador lee `CLAUDE.md` y delega:

```
"sincroniza la tesis desde Drive"
→ doc-agent: descarga el .md y lo divide en capítulos

"busca papers sobre redes neuronales recurrentes"
→ academic-agent: Google Scholar filtrado 2020-2026

"revisa el capítulo 2"
→ review-agent: coherencia, estilo académico, citas pendientes

"exporta la bibliografía y verifica las citas"
→ zotero-agent: export-bib + verify

"¿qué dice NotebookLM sobre la metodología?"
→ notebooklm-agent: notebook_query

"marca el capítulo 14 como revisado" / "registra que la muestra es N=12"
→ thesis-agent: actualiza thesis/thesis.yaml, valida y versiona
```

### Con OpenCode

Mismo lenguaje natural, o invocar sub-agentes directamente con `@`:

```
@doc-agent sincroniza la tesis
@academic-agent busca papers sobre transformers para NLP
@review-agent revisa el capítulo 3
@thesis-agent actualiza el estado del capítulo 14 a revisado
```

### Con otros IDEs agénticos (Antigravity, Cursor, Windsurf...)

`AGENTS.md` en la raíz es el estándar cruzado de herramientas que estos IDEs leen como
instrucciones del repo — a diferencia de `CLAUDE.md`/`opencode.json`, es autocontenido y
no usa sintaxis específica de una herramienta (nada de `Agent()` ni `@agente`): describe
la tabla de routing y pide leer `.claude/agents/<rol>.md` para los detalles de cada rol y
actuar en consecuencia. Cualquier herramienta con lectura de archivos + bash/edit puede
seguirlo.

No se documentan aquí convenciones específicas de Antigravity (p. ej. `.agent/rules/`,
`.agent/skills/`, `.agent/workflows/`) porque no pudimos confirmar contra la
documentación oficial si el directorio es `.agent/` o `.agents/` (fuentes de terceros
discrepan); si quieres esa capa de integración nativa, confírmalo en tu instalación local
de Antigravity antes de crear esos archivos.

---

## Scripts

Los scripts se usan vía `uv run python scripts/<nombre>.py`. Los sub-agentes los ejecutan automáticamente; también se pueden correr manualmente.

### `convert.py` — Conversión .md → .docx (entregable Word)

```bash
uv run python scripts/convert.py md-to-docx thesis/tesis.md exports/tesis.docx
```

Usa pandoc internamente. La tesis vive en Markdown (el archivo en Drive ya es `.md`),
así que solo se convierte en el sentido `.md → .docx` para generar el entregable en Word.

### `split.py` — Divide .md en capítulos

```bash
# Previsualizar los capítulos detectados sin escribir nada:
uv run python scripts/split.py thesis/tesis.md --dry-run

# Validar que lo detectado coincide con el registro de thesis.yaml (aborta si diverge):
uv run python scripts/split.py thesis/tesis.md --check-anchor

# Default: divide en headings H1 ('# Capítulo')
uv run python scripts/split.py thesis/tesis.md

# Si el doc usa H2 como capítulos:
uv run python scripts/split.py thesis/tesis.md --level 2
```

Genera:
- `thesis/chapters/NN_nombre-capitulo.md` — un archivo por capítulo
- `thesis/INDEX.md` — tabla de contenidos con links

Cada capítulo tiene links de navegación (`← anterior | INDEX | siguiente →`) al inicio y al final.

**Garantías de exactitud** (para que lo partido sean *realmente* las secciones):
- Ignora los `#` dentro de bloques de código cercados (``` ``` ```` / `~~~`) — un comentario de shell no se toma por capítulo.
- Verifica **integridad round-trip**: preámbulo + secciones reconstruyen el original sin perder un carácter (aborta si no).
- `--dry-run` muestra la lista de títulos + conteo para confirmar antes de escribir.
- `--check-anchor` cruza el resultado contra `thesis/thesis.yaml` y aborta si el conteo o los nombres divergen.

### `merge.py` — Une capítulos → .docx

```bash
uv run python scripts/merge.py
uv run python scripts/merge.py --verify-only exports/tesis_2026-07-02.docx   # re-verifica sin fusionar
```

Lee el orden desde `thesis/INDEX.md`, elimina los bloques de navegación, concatena todos los capítulos y exporta `exports/tesis_YYYY-MM-DD.docx` vía pandoc.

**Verificación automática** (no opcional): tras generar el `.docx`, confirma que existe, pesa más de 0 bytes y tiene tantos encabezados de nivel 1 como capítulos declarados en `INDEX.md`. Si algo no cuadra, `merge.py` falla (`exit 1`) en vez de reportar éxito.

### `gdrive_sync.py` — Sync con Google Drive

```bash
uv run python scripts/gdrive_sync.py download          # descarga el .md desde Drive → thesis/
uv run python scripts/gdrive_sync.py upload exports/tesis_2026-06-25.docx
```

Requiere `credentials.json` y `GDRIVE_FILE_ID` / `GDRIVE_FOLDER_ID` en `.env`.

### `thesis_state.py` — Documento de la verdad (ancla)

```bash
uv run python scripts/thesis_state.py show        # resumen de hechos de la tesis
uv run python scripts/thesis_state.py validate    # estructura + drift vs chapters/ (exit≠0 si falla)
uv run python scripts/thesis_state.py bump --summary "..."   # sube version + CHANGELOG (thesis-agent)
```

Lee/valida `thesis/thesis.yaml`. `validate` es determinista (no depende de ningún LLM) y
comprueba: campos obligatorios, que los capítulos declarados coincidan con
`thesis/chapters/`, que la numeración `NN_` sea correcta y secuencial (1..N sin
huecos/duplicados), y que `thesis/INDEX.md` (si existe) referencie cada capítulo.

### `zotero_client.py` — Gestión de bibliografía

```bash
uv run python scripts/zotero_client.py search "aprendizaje automático"
uv run python scripts/zotero_client.py export-bib                        # → references/bibliography.bib
uv run python scripts/zotero_client.py verify --dir thesis/chapters      # citas sin entrada en .bib
```

Requiere Zotero Desktop corriendo con Better BibTeX instalado. `verify` valida también el
**formato** de cada citekey (no solo si existe en el `.bib`): una cita mal formada como
`[@clave rota]` o `[@]` aborta (`exit 1`) en vez de ser ignorada en silencio.

### `log_change.py` — Registrar en CHANGELOG.json

```bash
uv run python scripts/log_change.py --action sync --agent doc-agent --summary "Sync de tesis desde Drive"
```

Genera la entrada del CHANGELOG a partir de `git diff` real (archivos modificados + no
rastreados), no de lo que el agente narre. Si no hay cambios reales en el repo, falla en
vez de escribir una entrada vacía — sirve de red contra reportes sin respaldo.

---

## Flujos típicos

### Sync completo Drive → capítulos .md

```bash
uv run python scripts/gdrive_sync.py download              # → thesis/tesis.md (Drive ya está en Markdown)
uv run python scripts/split.py thesis/tesis.md --dry-run   # confirmar títulos + conteo antes de escribir
uv run python scripts/split.py thesis/tesis.md --check-anchor  # partir validando contra thesis.yaml
uv run python scripts/thesis_state.py validate            # portero: confirmar que no hay drift
```

### Editar y exportar a Word

```
1. Editar thesis/chapters/*.md
2. uv run python scripts/merge.py  →  exports/tesis_FECHA.docx
3. uv run python scripts/gdrive_sync.py upload exports/tesis_FECHA.docx
```

### Ciclo bibliográfico

```bash
uv run python scripts/zotero_client.py search "<tema>"           # encontrar citekey
# Editar .md: insertar [@citekey] donde corresponda
uv run python scripts/zotero_client.py export-bib                # actualizar bibliography.bib
uv run python scripts/zotero_client.py verify --dir thesis/chapters  # confirmar sin faltantes
```

---

## Estructura del repo

```
TesisHelper/
├── CLAUDE.md                   # instrucciones del orquestador (Claude Code)
├── AGENTS.md                   # instrucciones autocontenidas del orquestador (Antigravity, OpenCode, Cursor, Windsurf...)
├── opencode.json               # config OpenCode: agentes, MCP, permisos
├── pyproject.toml              # dependencias Python (uv)
├── uv.lock                     # lock file
├── .env.example                # variables de entorno requeridas
├── CHANGELOG.json              # registro de operaciones por fecha
├── .claude/
│   ├── settings.json           # config Claude Code: MCP, permisos
│   └── agents/                 # instrucciones por sub-agente (Claude Code)
├── .opencode/
│   └── agents/                 # instrucciones por sub-agente (OpenCode)
├── scripts/
│   ├── convert.py              # .md → .docx vía pandoc (entregable Word)
│   ├── split.py                # .md → capítulos + INDEX.md
│   ├── merge.py                # capítulos → .md → .docx
│   ├── gdrive_sync.py          # descarga/sube desde Google Drive
│   ├── thesis_state.py         # lee/valida/versiona el documento de la verdad
│   ├── log_change.py           # registra CHANGELOG.json desde el git diff real
│   ├── analisis_usabilidad.py  # estadística SUS/TAM de los resultados de usabilidad
│   └── zotero_client.py        # busca, exporta y verifica bibliografía Zotero
├── thesis/
│   ├── thesis.yaml             # documento de la verdad (metadatos, decisiones, invariantes)
│   ├── INDEX.md                # tabla de contenidos (generado por split.py)
│   └── chapters/               # capítulos .md (generados por split.py)
├── exports/                    # .docx para entrega
└── references/
    └── bibliography.bib        # exportado desde Zotero
```

---

## Convenciones

- **Documento de la verdad**: `thesis/thesis.yaml` guarda los hechos e invariantes; solo el `thesis-agent` lo escribe, el resto lo lee
- **Citas**: formato Pandoc `[@citekey]` o `[@citekey, p. 42]`
- **Capítulos**: `thesis/chapters/NN_nombre.md` (NN con cero: `01`, `02`...)
- **Exports**: `exports/tesis_YYYY-MM-DD.docx`
- **Papers**: años 2020-2026 por defecto; fuera de rango solo si el usuario lo marca como fundamental
- **Idioma**: español
- **Credenciales**: `credentials.json`, `token.json`, `.env` — nunca en git (están en `.gitignore`)
