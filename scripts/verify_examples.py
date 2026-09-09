#!/usr/bin/env python3
"""Convert the documented examples and check their actual OOXML content."""
from __future__ import annotations

import argparse
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'tests'))
from conftest import validate_package

CASES = [
    ('quickstart/report-de.md', ['--theme', 'classic'], ['table', 'math', 'footnote']),
    ('quickstart/report-en.md', ['--theme', 'classic'], ['table', 'math', 'footnote']),
    ('quickstart/formulas.md', [], ['math']),
    ('quickstart/images.md', ['--no-remote-images'], ['image']),
    ('demo.md', ['--toc', '--page-numbers', '--title-page', '--no-remote-images'], ['table', 'math', 'footnote', 'toc']),
]


def verify(directory: Path) -> None:
    from lxml import etree
    ns = {'w': 'http://schemas.openxmlformats.org/wordprocessingml/2006/main',
          'm': 'http://schemas.openxmlformats.org/officeDocument/2006/math'}
    checks = {'table': '//w:tbl', 'math': '//m:oMath',
              'footnote': '//w:footnoteReference', 'image': '//w:drawing',
              'toc': '//w:instrText[contains(., "TOC")]'}
    directory.mkdir(parents=True, exist_ok=True)
    targets = [directory / (Path(source).stem + '.docx') for source, _, _ in CASES]
    if any(p.exists() for p in targets):
        raise RuntimeError('Example outputs already exist; choose an empty output directory.')
    for (source, options, features), target in zip(CASES, targets):
        command = [sys.executable, '-m', 'md2word', str(ROOT / 'examples' / source),
                   '-o', str(target), *options]
        result = subprocess.run(command, cwd=ROOT, capture_output=True, text=True)
        if result.returncode or result.stderr.strip():
            raise RuntimeError(f'{source}: exit {result.returncode}\n{result.stdout}\n{result.stderr}')
        problems = validate_package(target)
        if problems:
            raise RuntimeError(f'{source}: invalid package: {problems}')
        with zipfile.ZipFile(target) as package:
            tree = etree.fromstring(package.read('word/document.xml'))
            for feature in features:
                if not tree.xpath(checks[feature], namespaces=ns):
                    raise RuntimeError(f'{source}: missing {feature}')
            if source.endswith('formulas.md'):
                text = ''.join(tree.xpath('//w:t/text()', namespaces=ns))
                if '$100' not in text or '$50' not in text:
                    raise RuntimeError('Literal currency was lost from the formula example')
            if source.startswith('quickstart/report-'):
                styles = etree.fromstring(package.read('word/styles.xml'))
                font = styles.xpath('//w:style[@w:styleId="Normal"]/w:rPr/w:rFonts/@w:ascii', namespaces=ns)
                if font != ['Times New Roman']:
                    raise RuntimeError(f'{source}: classic body font not applied: {font}')
        print(f'OK {source}: package + {", ".join(features)}')


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir', type=Path, help='Keep results in this output directory')
    args = parser.parse_args()
    try:
        if args.output_dir:
            verify(args.output_dir.resolve())
        else:
            with tempfile.TemporaryDirectory(prefix='md2word-examples-') as temp:
                verify(Path(temp))
    except (RuntimeError, OSError) as error:
        print(error, file=sys.stderr)
        return 1
    print(f'{len(CASES)} examples verified')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
