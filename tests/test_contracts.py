"""Tests de los contratos de archivo: formato de citekey (zotero_client) y
numeración/esquema de capítulos (thesis_state). Fallar ruidoso ante input
inválido en vez de que un agente lo "arregle" a su criterio.
"""
import copy
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(REPO_ROOT / "scripts"))

import zotero_client  # noqa: E402
import thesis_state  # noqa: E402


def test_extract_citekeys_multiple_citations():
    text = "Cita múltiple [@garcia2024; @faltante2023]."
    assert zotero_client._extract_citekeys(text) == ["garcia2024", "faltante2023"]


def test_extract_citekeys_strips_locator():
    text = "Con locator [@garcia2024, p. 42]."
    assert zotero_client._extract_citekeys(text) == ["garcia2024"]


def test_extract_citekeys_flags_malformed_as_tokens():
    """Los tokens rotos se devuelven tal cual para que el llamador los marque;
    antes el regex los perdía en silencio (ni 'missing' ni 'malformed')."""
    assert zotero_client._extract_citekeys("[@]") == [""]
    assert zotero_client._extract_citekeys("[@clave rota]") == ["clave rota"]


def test_verify_aborts_on_malformed_citekey(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    (tmp_path / "chapters").mkdir()
    (tmp_path / "chapters" / "01_x.md").write_text("[@clave rota]\n", encoding="utf-8")
    bib = tmp_path / "bibliography.bib"
    bib.write_text("@article{garcia2024,\n  title={x}\n}\n", encoding="utf-8")
    monkeypatch.setattr(zotero_client, "BIB_PATH", bib)

    import pytest
    with pytest.raises(SystemExit) as exc_info:
        zotero_client.verify(str(tmp_path / "chapters"))
    assert exc_info.value.code == 1


def _base_anchor() -> dict:
    return {
        "schema_version": 1, "version": 1, "updated": "2026-01-01",
        "meta": {"universidad": "X", "anio": 2026, "asignatura": "Y", "idioma": "es"},
        "pregunta_investigacion": "?", "objetivo_general": "x",
        "objetivos_especificos": {"OE1": "a"}, "hipotesis": {}, "variables": {},
        "metodologia": {}, "glosario": {},
        "capitulos": [
            {"n": 1, "archivo": "01_intro.md"},
            {"n": 2, "archivo": "02_marco.md"},
        ],
    }


def test_chapter_numbering_valid_passes(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(thesis_state, "CHAPTERS_DIR", tmp_path / "chapters")
    monkeypatch.setattr(thesis_state, "INDEX_PATH", tmp_path / "INDEX.md")
    data = _base_anchor()
    errors = thesis_state.validate(data)
    assert not any("numeración" in e.lower() for e in errors)


def test_chapter_numbering_missing_zero_pad_fails(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(thesis_state, "CHAPTERS_DIR", tmp_path / "chapters")
    monkeypatch.setattr(thesis_state, "INDEX_PATH", tmp_path / "INDEX.md")
    data = _base_anchor()
    data["capitulos"][0]["archivo"] = "1_intro.md"
    errors = thesis_state.validate(data)
    assert any("debería empezar con '01_'" in e for e in errors)


def test_chapter_numbering_duplicate_fails(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(thesis_state, "CHAPTERS_DIR", tmp_path / "chapters")
    monkeypatch.setattr(thesis_state, "INDEX_PATH", tmp_path / "INDEX.md")
    data = _base_anchor()
    data["capitulos"][1]["n"] = 1
    errors = thesis_state.validate(data)
    assert any("secuencial" in e for e in errors)


def test_index_schema_missing_section_fails(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(thesis_state, "CHAPTERS_DIR", tmp_path / "chapters")
    index_path = tmp_path / "INDEX.md"
    monkeypatch.setattr(thesis_state, "INDEX_PATH", index_path)
    index_path.write_text("# Índice\n\nSin la sección esperada.\n", encoding="utf-8")

    data = _base_anchor()
    errors = thesis_state.validate(data)
    assert any("no tiene la sección" in e for e in errors)


def test_index_schema_valid_passes(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    monkeypatch.setattr(thesis_state, "CHAPTERS_DIR", tmp_path / "chapters")
    index_path = tmp_path / "INDEX.md"
    monkeypatch.setattr(thesis_state, "INDEX_PATH", index_path)
    index_path.write_text(
        "# Índice\n\n## Capítulos\n\n"
        "1. [Intro](chapters/01_intro.md)\n"
        "2. [Marco](chapters/02_marco.md)\n",
        encoding="utf-8",
    )
    data = _base_anchor()
    errors = thesis_state.validate(data)
    assert not any("INDEX.md" in e for e in errors)
