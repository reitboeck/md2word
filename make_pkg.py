#!/usr/bin/env python3
"""Builds a macOS installer package (.pkg) for md2word.

  python3 make_pkg.py              # build, verify, report
  python3 make_pkg.py --rebuild     # rebuild the executable first
  python3 make_pkg.py --sign "Developer ID Installer: Name (TEAMID)"

The package installs the standalone build — no Python needed on the target
machine — and puts the command on the PATH:

  /usr/local/lib/md2word/     the PyInstaller bundle
  /usr/local/bin/md2word      a relative symlink into it

macOS only. The result is architecture-specific: a package built on Apple
Silicon does not run on an Intel Mac, and PyInstaller cannot cross-build.
"""

from __future__ import annotations

import argparse
import os
import platform
import plistlib
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
IDENTIFIER = "de.indianerbande.md2word"
INSTALL_LIB = "usr/local/lib/md2word"
INSTALL_BIN = "usr/local/bin"


def die(message: str) -> "NoReturn":  # type: ignore[valid-type]
    print(f"Error: {message}", file=sys.stderr)
    raise SystemExit(1)


def run(command: list[str], **kwargs) -> subprocess.CompletedProcess:
    return subprocess.run(command, check=False, capture_output=True, text=True, **kwargs)


def version() -> str:
    text = (ROOT / "md2word" / "__init__.py").read_text(encoding="utf-8")
    for line in text.splitlines():
        if line.startswith("__version__"):
            return line.split("=", 1)[1].strip().strip('"').strip("'")
    die("could not read __version__")


def check_platform() -> None:
    if platform.system() != "Darwin":
        die("this script builds a macOS package and only runs on macOS")
    for tool in ("pkgbuild", "pkgutil"):
        if shutil.which(tool) is None:
            die(f"{tool} is missing — install the Xcode command line tools:\n"
                "  xcode-select --install")


def ensure_executable(rebuild: bool) -> Path:
    """The standalone directory build, rebuilt if asked or missing."""
    binary = ROOT / "dist" / "md2word" / "md2word"
    if rebuild or not binary.exists():
        print("Building the standalone executable ...")
        result = subprocess.run([sys.executable, str(ROOT / "make_exe.py"), "--clean"])
        if result.returncode != 0:
            die("make_exe.py failed")
    if not binary.exists():
        die(f"expected the build at {binary}")
    return binary.parent


def build_payload(bundle: Path, staging: Path) -> Path:
    """Lays out the file tree exactly as it should appear on the target disk."""
    pkgroot = staging / "pkgroot"
    lib = pkgroot / INSTALL_LIB
    lib.parent.mkdir(parents=True, exist_ok=True)

    shutil.copytree(bundle, lib, symlinks=True)

    # Strip the quarantine flag: a downloaded or copied build carries it, and
    # it would make the installed program refuse to start. com.apple.provenance
    # cannot be removed this way — macOS re-applies it to every file it
    # creates. pkgbuild therefore ships an AppleDouble companion (._name) per
    # affected file, which is only a transport format: unpacking merges it back
    # into the extended attributes. verify() asserts that none of them
    # materialise as real files.
    run(["xattr", "-cr", str(lib)])

    binaries = pkgroot / INSTALL_BIN
    binaries.mkdir(parents=True, exist_ok=True)
    # Relative, so the link resolves no matter where the volume is mounted
    # while installing.
    (binaries / "md2word").symlink_to(Path("..") / "lib" / "md2word" / "md2word")

    return pkgroot


def build_package(pkgroot: Path, target: Path, sign: str | None) -> None:
    command = [
        "pkgbuild",
        "--root", str(pkgroot),
        "--identifier", IDENTIFIER,
        "--version", version(),
        "--install-location", "/",
        "--ownership", "recommended",
    ]
    if sign:
        command += ["--sign", sign]
    command.append(str(target))

    result = run(command)
    if result.returncode != 0:
        die("pkgbuild failed:\n" + (result.stderr or result.stdout))


# ----------------------------------------------------------------------
# Verification
# ----------------------------------------------------------------------
def verify(pkg: Path) -> list[str]:
    """Unpacks the package and checks that it would install what we intend."""
    problems: list[str] = []

    info = run(["pkgutil", "--check-signature", str(pkg)])
    signed = "Status: signed" in info.stdout

    with tempfile.TemporaryDirectory() as tmp:
        expanded = Path(tmp) / "expanded"
        result = run(["pkgutil", "--expand-full", str(pkg), str(expanded)])
        if result.returncode != 0:
            problems.append("pkgutil could not expand the package")
            return problems

        payload = expanded / "Payload"
        if not payload.is_dir():
            problems.append("no Payload directory in the package")
            return problems

        binary = payload / INSTALL_LIB / "md2word"
        link = payload / INSTALL_BIN / "md2word"

        if not binary.is_file():
            problems.append(f"the executable is missing at {INSTALL_LIB}/md2word")
        elif not os.access(binary, os.X_OK):
            problems.append("the executable is not marked executable")

        if not link.is_symlink():
            problems.append(f"{INSTALL_BIN}/md2word is not a symlink")
        else:
            resolved = (link.parent / os.readlink(link)).resolve()
            if resolved != binary.resolve():
                problems.append(f"the symlink points at {os.readlink(link)}, not at the binary")

        # AppleDouble companions are a transport format for extended
        # attributes and must merge back on extraction. If any survives as a
        # file, installing would litter the target disk with ._ entries.
        strays = sorted(p.relative_to(payload) for p in payload.rglob("._*"))
        if strays:
            problems.append(
                f"{len(strays)} AppleDouble files would be installed, e.g. {strays[0]}"
            )

        # The data files that the runtime needs (see md2word.spec)
        for needed in (
            "docx/templates/default.docx",
            "docx/templates/default-footer.xml",
            "latex2mathml/unimathsymbols.txt",
        ):
            hits = list((payload / INSTALL_LIB).rglob(needed))
            if not hits:
                problems.append(f"data file missing from the payload: {needed}")

        # Run the packaged binary straight out of the payload
        if binary.is_file():
            problems += smoke_test(binary)

    if not signed:
        print("  note: the package is not signed (no Developer ID available)")
    return problems


def smoke_test(binary: Path) -> list[str]:
    """Converts a document with the binary taken from the payload."""
    problems: list[str] = []
    sample = (
        "---\ntitle: Package check\nlang: de-DE\n---\n\n"
        "# Heading\n\nText with **emphasis**, `code`, a footnote[^1] and $E = mc^2$.\n\n"
        "- item\n- another\n\n| A | B |\n|---|---|\n| 1 | 2 |\n\n"
        "```python\ndef f():\n    return 42\n```\n\n[^1]: The note.\n"
    )
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp) / "check.md"
        target = Path(tmp) / "check.docx"
        source.write_text(sample, encoding="utf-8")

        result = subprocess.run(
            [str(binary), str(source), "-o", str(target), "--toc", "--page-numbers", "-q"],
            capture_output=True, text=True, timeout=180,
            env={"PATH": "/usr/bin:/bin", "HOME": tmp},
        )
        if result.returncode != 0:
            return [f"the packaged binary failed: {result.stderr.strip()[:300]}"]
        if not target.exists():
            return ["the packaged binary produced no file"]

        with zipfile.ZipFile(target) as archive:
            names = set(archive.namelist())
            for part in ("word/document.xml", "word/footnotes.xml", "word/numbering.xml"):
                if part not in names:
                    problems.append(f"the result lacks {part}")
            body = archive.read("word/document.xml").decode("utf-8")
            if "officeDocument/2006/math" not in body:
                problems.append("no equation in the result — is latex2mathml bundled?")
            if "Inhaltsverzeichnis" not in body:
                problems.append("the German TOC heading is missing — is i18n bundled?")
    return problems


# ----------------------------------------------------------------------
def main() -> int:
    parser = argparse.ArgumentParser(
        description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument("--rebuild", action="store_true",
                        help="Rebuild the standalone executable before packaging")
    parser.add_argument("--sign", metavar="IDENTITY",
                        help='Signing identity, e.g. "Developer ID Installer: Name (TEAMID)"')
    parser.add_argument("--no-test", action="store_true", help="Skip the verification pass")
    args = parser.parse_args()

    check_platform()
    os.chdir(ROOT)

    bundle = ensure_executable(args.rebuild)
    arch = platform.machine()
    target = ROOT / "dist" / f"md2word-{version()}-macos-{arch}.pkg"
    target.unlink(missing_ok=True)

    with tempfile.TemporaryDirectory() as staging:
        print(f"Assembling the payload for {arch} ...")
        pkgroot = build_payload(bundle, Path(staging))
        print("Building the package ...")
        build_package(pkgroot, target, args.sign)

    size = target.stat().st_size / 1024 / 1024
    print(f"\n  Package : {target}")
    print(f"  Size    : {size:.1f} MB")
    print(f"  Installs: /{INSTALL_LIB}  and  /{INSTALL_BIN}/md2word")

    if not args.no_test:
        print("\nVerifying ...")
        problems = verify(target)
        if problems:
            for problem in problems:
                print(f"  ✗ {problem}")
            die("the package did not verify")
        print("  the package installs the right files and the binary converts correctly.")

    if not args.sign:
        print(
            "\nThe package is unsigned. On the installing machine Gatekeeper will\n"
            "refuse a double-click; right-click the file and choose Open, or run:\n"
            f"  sudo installer -pkg {target.name} -target /\n"
            "For distribution, sign and notarise it with an Apple developer account:\n"
            '  python3 make_pkg.py --sign "Developer ID Installer: Name (TEAMID)"\n'
            "  xcrun notarytool submit ... --wait  &&  xcrun stapler staple ..."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
