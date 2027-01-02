"""Tests for copying unlisted preview HTML pages during site build. Offline; fictional cards."""

from __future__ import annotations

import pytest
from test_site import Site, make_card, write_card

from me_atlas import site

SAMPLE_BYTES = {
    "preview-example-autoimmunity.html": (
        b"<!doctype html><html><head><title>Autoimmunity Preview</title></head>\r\n"
        b"<body><p>Fictional preview \xe2\x80\x94 autoimmunity.</p></body></html>\r\n"
    ),
    "preview-ground-rules-rev4.html": (
        b"<!doctype html><html><head><title>Ground Rules Preview</title></head>\n"
        b"<body><p>Fictional preview \xc3\xa6\xc3\xb8\xc3\xa5 ground rules.</p></body></html>\n"
    ),
}


@pytest.fixture
def built_site(tmp_path) -> Site:
    s = Site(tmp_path)
    write_card(s.cards, make_card("fictional-hypothesis", "Fictional hypothesis", 2))
    return s


def _populate_previews(directory, source_names=tuple(SAMPLE_BYTES)) -> None:
    directory.mkdir(parents=True, exist_ok=True)
    for name in source_names:
        (directory / name).write_bytes(SAMPLE_BYTES[name])


def test_both_preview_files_copied_verbatim_from_default_dir(built_site: Site):
    default_dir = built_site.root / "docs" / "pm"
    _populate_previews(default_dir)

    result = built_site.build()
    assert result.errors == []

    for source_name, target_name in site.PREVIEW_FILES:
        dest = built_site.out / "preview" / target_name
        assert dest.is_file()
        assert dest.read_bytes() == SAMPLE_BYTES[source_name]
        assert dest in result.written


def test_explicit_preview_dir_and_cli_option(built_site: Site, tmp_path):
    custom_dir = tmp_path / "custom-previews"
    _populate_previews(custom_dir)

    result = built_site.build(preview_dir=custom_dir)
    assert result.errors == []
    for source_name, target_name in site.PREVIEW_FILES:
        dest = built_site.out / "preview" / target_name
        assert dest.read_bytes() == SAMPLE_BYTES[source_name]
        assert dest in result.written

    cli_dir = tmp_path / "cli-previews"
    _populate_previews(cli_dir)
    assert built_site.run(extra=["--preview-dir", str(cli_dir)]) == 0
    for source_name, target_name in site.PREVIEW_FILES:
        assert (built_site.out / "preview" / target_name).read_bytes() == SAMPLE_BYTES[source_name]


@pytest.mark.parametrize("create_empty_dir", [False, True])
def test_absent_or_empty_preview_dir_is_skipped_cleanly(built_site: Site, create_empty_dir: bool):
    default_dir = built_site.root / "docs" / "pm"
    if create_empty_dir:
        default_dir.mkdir(parents=True)
        (default_dir / "unrelated.html").write_text("<html></html>", encoding="utf-8")

    result = built_site.build()
    assert result.errors == []
    assert all(w.startswith(("glossary term ", "last run:")) for w in result.warnings)
    assert all(w.startswith("[nb]") for w in result.translation_warnings)
    assert not (built_site.out / "preview").exists()
    assert not any(p.parent.name == "preview" for p in result.written)


@pytest.mark.parametrize(
    ("present", "missing"),
    [
        (site.PREVIEW_FILES[0], site.PREVIEW_FILES[1]),
        (site.PREVIEW_FILES[1], site.PREVIEW_FILES[0]),
    ],
)
def test_partial_preview_dir_copies_only_present_file(built_site: Site, present, missing):
    default_dir = built_site.root / "docs" / "pm"
    _populate_previews(default_dir, [present[0]])

    result = built_site.build()
    assert result.errors == []

    present_dest = built_site.out / "preview" / present[1]
    missing_dest = built_site.out / "preview" / missing[1]
    assert present_dest.read_bytes() == SAMPLE_BYTES[present[0]]
    assert present_dest in result.written
    assert not missing_dest.exists()
    assert missing_dest not in result.written


def test_goatcounter_does_not_modify_copied_preview_files(built_site: Site):
    _populate_previews(built_site.root / "docs" / "pm")

    result = built_site.build(goatcounter="me-atlas")
    assert result.errors == []
    assert "goatcounter" in (built_site.out / "index.html").read_text(encoding="utf-8").lower()

    for source_name, target_name in site.PREVIEW_FILES:
        dest = built_site.out / "preview" / target_name
        raw = dest.read_bytes()
        assert raw == SAMPLE_BYTES[source_name]
        assert b"goatcounter" not in raw.lower()


def test_rendered_pages_and_data_export_never_reference_previews(built_site: Site):
    _populate_previews(built_site.root / "docs" / "pm")

    result = built_site.build()
    assert result.errors == []

    forbidden = ("preview/", "autoimmunity.html", "ground-rules.html")
    site_html = [p for p in built_site.out.rglob("*.html") if p.parent.name != "preview"]
    assert any(p.parent == built_site.out for p in site_html)
    assert any(p.parent.name == "nb" for p in site_html)

    data_files = [p for p in (built_site.out / "data").rglob("*") if p.is_file()]
    assert data_files

    for path in [*site_html, *data_files]:
        text = path.read_bytes().decode("utf-8", errors="ignore")
        for needle in forbidden:
            assert needle not in text, f"{path.relative_to(built_site.out)} references {needle!r}"
