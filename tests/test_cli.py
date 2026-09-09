"""Command line: arguments, file names, batch processing, error cases."""

from __future__ import annotations

import io
import os
import sys

import pytest
from docx import Document

from md2word.cli import main


@pytest.fixture
def workdir(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    return tmp_path


def write(path, text="# Title\n\nA paragraph.\n"):
    path.write_text(text, encoding="utf-8")
    return path


# ----------------------------------------------------------------------
def test_default_output_name(workdir, capsys):
    write(workdir / "report.md")
    assert main(["report.md"]) == 0
    assert (workdir / "report.docx").is_file()


def test_explicit_output(workdir):
    write(workdir / "a.md")
    assert main(["a.md", "-o", "target.docx"]) == 0
    assert (workdir / "target.docx").is_file()


def test_output_directory_is_created(workdir):
    write(workdir / "a.md")
    assert main(["a.md", "-d", "build/subdir"]) == 0
    assert (workdir / "build" / "subdir" / "a.docx").is_file()


def test_batch_conversion(workdir):
    for name in ("one.md", "two.md", "three.md"):
        write(workdir / name)
    assert main(["one.md", "two.md", "three.md", "-d", "out"]) == 0
    assert sorted(p.name for p in (workdir / "out").iterdir()) == [
        "one.docx",
        "three.docx",
        "two.docx",
    ]


def test_glob_pattern(workdir):
    for name in ("a.md", "b.md"):
        write(workdir / name)
    assert main(["*.md", "-d", "out"]) == 0
    assert len(list((workdir / "out").iterdir())) == 2


def test_existing_target_is_protected(workdir, capsys):
    write(workdir / "a.md")
    (workdir / "a.docx").write_text("old")
    assert main(["a.md"]) == 1
    assert (workdir / "a.docx").read_text() == "old"
    assert "already exists" in capsys.readouterr().err


def test_force_overwrites(workdir):
    write(workdir / "a.md")
    (workdir / "a.docx").write_text("old")
    assert main(["a.md", "--force"]) == 0
    assert (workdir / "a.docx").read_bytes()[:2] == b"PK"


@pytest.mark.parametrize("force", [False, True])
def test_source_cannot_be_its_own_target(workdir, capsys, force):
    source = write(workdir / "source.md", "# Must survive\n")
    original = source.read_bytes()
    argv = ["source.md", "-o", "source.md"]
    if force:
        argv.append("--force")

    assert main(argv) == 1
    assert source.read_bytes() == original
    assert "source and target are the same file" in capsys.readouterr().err


@pytest.mark.parametrize("link_kind", ["symlink", "hardlink"])
def test_force_rejects_alias_of_source(workdir, capsys, link_kind):
    source = write(workdir / "source.md", "# Must survive\n")
    alias = workdir / "alias.md"
    if link_kind == "symlink":
        alias.symlink_to(source)
    else:
        os.link(source, alias)
    original = source.read_bytes()

    assert main(["source.md", "-o", "alias.md", "--force"]) == 1
    assert source.read_bytes() == original
    assert alias.read_bytes() == original
    assert "source and target are the same file" in capsys.readouterr().err


def test_missing_input_reports_error(workdir, capsys):
    assert main(["missing.md"]) == 1
    assert "file not found" in capsys.readouterr().err


def test_output_with_multiple_inputs_is_rejected(workdir, capsys):
    write(workdir / "a.md")
    write(workdir / "b.md")
    with pytest.raises(SystemExit) as exc:
        main(["a.md", "b.md", "-o", "one.docx"])
    assert exc.value.code == 2


def test_stdin_input(workdir, monkeypatch):
    monkeypatch.setattr(sys, "stdin", io.StringIO("# From the pipe\n\nText"))
    assert main(["-", "-o", "pipe.docx"]) == 0
    document = Document(str(workdir / "pipe.docx"))
    assert any("From the pipe" in p.text for p in document.paragraphs)


def test_quiet_suppresses_status(workdir, capsys):
    write(workdir / "a.md")
    main(["a.md", "--quiet"])
    assert capsys.readouterr().out == ""


def test_status_line_mentions_target(workdir, capsys):
    write(workdir / "a.md")
    main(["a.md"])
    assert "a.docx" in capsys.readouterr().out


def test_no_arguments_shows_help(capsys):
    assert main([]) == 2
    assert "usage" in capsys.readouterr().out.lower()


def test_version_flag(capsys):
    with pytest.raises(SystemExit) as exc:
        main(["--version"])
    assert exc.value.code == 0
    assert "md2word" in capsys.readouterr().out


def test_list_pygments_styles(capsys):
    assert main(["--list-pygments-styles"]) == 0
    assert "friendly" in capsys.readouterr().out


def test_batch_continues_after_failure(workdir, capsys):
    write(workdir / "good.md")
    assert main(["missing.md", "good.md", "-d", "out"]) == 1
    assert (workdir / "out" / "good.docx").is_file()


# ----------------------------------------------------------------------
# Argument handling
# ----------------------------------------------------------------------
def test_margin_sets_all_sides(workdir):
    write(workdir / "a.md")
    main(["a.md", "--margin", "12"])
    section = Document(str(workdir / "a.docx")).sections[0]
    for value in (section.top_margin, section.bottom_margin, section.left_margin):
        assert abs(value.mm - 12) < 0.5


def test_specific_margin_wins_over_general(workdir):
    write(workdir / "a.md")
    main(["a.md", "--margin", "12", "--margin-left", "40"])
    section = Document(str(workdir / "a.docx")).sections[0]
    assert abs(section.left_margin.mm - 40) < 0.5
    assert abs(section.top_margin.mm - 12) < 0.5


def test_explicit_flags_are_detected():
    from md2word.cli import _explicit_options, build_parser

    parser = build_parser()
    seen = _explicit_options(["a.md", "--theme", "modern", "--toc"], parser)
    assert "theme" in seen and "toc" in seen
    assert "page_size" not in seen


def test_abbreviated_long_option_is_still_explicit():
    from md2word.cli import _explicit_options, build_parser

    parser = build_parser()
    args = parser.parse_args(["a.md", "--them", "modern"])
    assert args.theme == "modern"
    assert _explicit_options(["a.md", "--them", "modern"], parser) == {"theme"}


def test_no_highlight_maps_to_config():
    from md2word.cli import _explicit_options, build_parser, config_from_args

    parser = build_parser()
    argv = ["a.md", "--no-highlight"]
    args = parser.parse_args(argv)
    config = config_from_args(args, _explicit_options(argv, parser))
    assert config.highlight is False


def test_cli_metadata_overrides_front_matter(workdir):
    write(workdir / "a.md", "---\ntitle: From the front matter\n---\n\nText")
    main(["a.md", "--title", "From the command line"])
    assert Document(str(workdir / "a.docx")).core_properties.title == "From the command line"


def test_front_matter_theme_applies_its_palette(workdir):
    write(workdir / "a.md", "---\ntheme: classic\n---\n\n# Title\n\nText")

    assert main(["a.md"]) == 0

    document = Document(str(workdir / "a.docx"))
    assert document.styles["Normal"].font.name == "Times New Roman"


def test_abbreviated_cli_theme_beats_front_matter(workdir):
    write(workdir / "a.md", "---\ntheme: classic\n---\n\n# Title\n\nText")

    assert main(["a.md", "--them", "modern"]) == 0

    document = Document(str(workdir / "a.docx"))
    assert document.styles["Normal"].font.name == "Segoe UI"


def test_pygments_style_derives_code_background():
    from md2word.cli import _explicit_options, build_parser, config_from_args

    parser = build_parser()
    argv = ["a.md", "--pygments-style", "monokai"]
    args = parser.parse_args(argv)
    config = config_from_args(args, _explicit_options(argv, parser))
    assert config.code_bg != "F5F5F5", "a dark scheme needs a dark background"
