"""Tests de integridad para split.py y merge.py.

Garantizan lo que se pidió explícitamente para el harness: que lo partido
sean REALMENTE las secciones (no confunda `#` dentro de bloques de código),
que split→merge no pierda contenido, y que el cruce con el ancla detecte
drift. Son la red de seguridad independiente del modelo: si un agente rompe
el pipeline, esto falla sin importar qué LLM lo causó.
"""
import shutil
import sys
from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import split as split_mod  # noqa: E402
import merge as merge_mod  # noqa: E402


SAMPLE_WITH_CODE_FENCE = """# Introducción

Texto de intro.

```bash
# esto es un comentario dentro de un bloque de código
echo hola
```

Más texto de la introducción.

# Marco teórico

Contenido del marco teórico.

## Subsección (no cuenta a nivel 1)

Detalle.
"""


def test_find_sections_ignores_code_fences():
    """Un `#` dentro de ```bash ... ``` NO debe contarse como capítulo."""
    _, sections = split_mod.find_sections(SAMPLE_WITH_CODE_FENCE, level=1)
    titles = [t for t, _ in sections]
    assert titles == ["Introducción", "Marco teórico"]


def test_find_sections_round_trip_integrity():
    """preámbulo + secciones debe reconstruir el original byte a byte."""
    preamble, sections = split_mod.find_sections(SAMPLE_WITH_CODE_FENCE, level=1)
    reconstructed = preamble + "".join(body for _, body in sections)
    assert reconstructed == SAMPLE_WITH_CODE_FENCE


def test_split_dry_run_does_not_write(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(split_mod, "CHAPTERS_DIR", tmp_path / "thesis" / "chapters")
    monkeypatch.setattr(split_mod, "INDEX_PATH", tmp_path / "thesis" / "INDEX.md")

    input_md = tmp_path / "tesis.md"
    input_md.write_text(SAMPLE_WITH_CODE_FENCE, encoding="utf-8")

    split_mod.split_md(str(input_md), level=1, dry_run=True)

    assert not (tmp_path / "thesis" / "chapters").exists()
    assert not (tmp_path / "thesis" / "INDEX.md").exists()


def test_split_writes_expected_chapters(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(split_mod, "CHAPTERS_DIR", tmp_path / "thesis" / "chapters")
    monkeypatch.setattr(split_mod, "INDEX_PATH", tmp_path / "thesis" / "INDEX.md")

    input_md = tmp_path / "tesis.md"
    input_md.write_text(SAMPLE_WITH_CODE_FENCE, encoding="utf-8")

    split_mod.split_md(str(input_md), level=1, dry_run=False)

    chapters_dir = tmp_path / "thesis" / "chapters"
    files = sorted(p.name for p in chapters_dir.glob("*.md"))
    assert files == ["01_introducción.md", "02_marco-teórico.md"]

    index_text = (tmp_path / "thesis" / "INDEX.md").read_text(encoding="utf-8")
    assert "01_introducción.md" in index_text
    assert "02_marco-teórico.md" in index_text


def test_check_anchor_detects_drift(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    thesis_yaml = tmp_path / "thesis" / "thesis.yaml"
    thesis_yaml.parent.mkdir(parents=True)
    monkeypatch.setattr(split_mod, "THESIS_YAML", thesis_yaml)

    chapters = [
        ("01_introduccion.md", "Introducción", "body"),
        ("02_marco-teorico.md", "Marco teórico", "body"),
    ]

    thesis_yaml.write_text(
        "capitulos:\n"
        "  - {n: 1, archivo: '01_introduccion.md'}\n"
        "  - {n: 2, archivo: '02_marco-teorico.md'}\n",
        encoding="utf-8",
    )
    assert split_mod.check_anchor(chapters) == 0

    thesis_yaml.write_text(
        "capitulos:\n"
        "  - {n: 1, archivo: '01_otra-cosa.md'}\n",
        encoding="utf-8",
    )
    assert split_mod.check_anchor(chapters) > 0


@pytest.mark.skipif(shutil.which("pandoc") is None, reason="pandoc no instalado")
def test_split_then_merge_round_trip(tmp_path, monkeypatch):
    """split → merge no debe perder ni duplicar secciones (verificado por
    merge.verify: N encabezados de nivel 1 en el .docx == N capítulos)."""
    monkeypatch.chdir(tmp_path)

    chapters_dir = tmp_path / "thesis" / "chapters"
    index_path = tmp_path / "thesis" / "INDEX.md"
    output_md = tmp_path / "thesis" / "thesis_completa.md"
    exports_dir = tmp_path / "exports"

    monkeypatch.setattr(split_mod, "CHAPTERS_DIR", chapters_dir)
    monkeypatch.setattr(split_mod, "INDEX_PATH", index_path)
    monkeypatch.setattr(merge_mod, "CHAPTERS_DIR", chapters_dir)
    monkeypatch.setattr(merge_mod, "INDEX_PATH", index_path)
    monkeypatch.setattr(merge_mod, "OUTPUT_MD", output_md)
    monkeypatch.setattr(merge_mod, "EXPORTS_DIR", exports_dir)

    input_md = tmp_path / "tesis.md"
    input_md.write_text(SAMPLE_WITH_CODE_FENCE, encoding="utf-8")
    split_mod.split_md(str(input_md), level=1, dry_run=False)

    merge_mod.merge()  # sys.exit(1) si algo falla — el test lo capturaría como error

    docx_files = list(exports_dir.glob("*.docx"))
    assert len(docx_files) == 1
    errors = merge_mod.verify(docx_files[0], expected_sections=2)
    assert errors == []


def test_merge_verify_detects_missing_file(tmp_path):
    errors = merge_mod.verify(tmp_path / "no-existe.docx", expected_sections=3)
    assert errors and "no existe" in errors[0]


def test_merge_verify_detects_section_count_mismatch(tmp_path, monkeypatch):
    pytest.importorskip("docx")
    if shutil.which("pandoc") is None:
        pytest.skip("pandoc no instalado")
    monkeypatch.chdir(tmp_path)

    mini_md = tmp_path / "mini.md"
    mini_md.write_text("# Solo un capítulo\n\ntexto\n", encoding="utf-8")
    mini_docx = tmp_path / "mini.docx"
    import subprocess
    subprocess.run(["pandoc", str(mini_md), "-o", str(mini_docx)], check=True)

    errors = merge_mod.verify(mini_docx, expected_sections=5)
    assert errors and "Se esperaban 5 secciones" in errors[0]
