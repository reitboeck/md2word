#!/usr/bin/env python3
"""Check local Markdown navigation and documented public option coverage."""
from __future__ import annotations

import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from markdown_it import MarkdownIt
from mdit_py_plugins.front_matter import front_matter_plugin
from md2word.cli import build_parser
from md2word.converter import _META_KEYS, _OPTION_KEYS

IGNORE = {'.git', '.venv', 'venv', 'build', 'dist', 'node_modules', '__pycache__', '.pytest_cache'}
MD = MarkdownIt('commonmark').enable('table').use(front_matter_plugin)


def requirement_name(spec: str) -> str:
    """Return the normalized distribution name at the start of a requirement."""
    match = re.match(r'[A-Za-z0-9][A-Za-z0-9._-]*', spec.strip())
    return match.group(0).lower().replace('_', '-') if match else ''


def files(directory: Path):
    for item in sorted(directory.iterdir()):
        if item.is_symlink() or item.name in IGNORE:
            continue
        if item.is_dir():
            yield from files(item)
        elif item.suffix == '.md':
            yield item


def slug(text: str) -> str:
    return re.sub(r'[^\w\- ]', '', text.lower()).replace(' ', '-')


def inspect(path: Path):
    tokens = MD.parse(path.read_text(encoding='utf-8'))
    anchors, links, counts = set(), [], {}
    for i, token in enumerate(tokens):
        if token.type == 'heading_open':
            inline = tokens[i + 1]
            text = ''.join(t.content for t in inline.children or []
                           if t.type in {'text', 'code_inline'})
            base = slug(text)
            count = counts.get(base, 0)
            anchor = f'{base}-{count}' if count else base
            while anchor in anchors:
                count += 1
                anchor = f'{base}-{count}'
            counts[base] = count + 1
            anchors.add(anchor)
        for child in token.children or []:
            if child.type == 'link_open':
                links.append(child.attrGet('href'))
            elif child.type == 'image':
                links.append(child.attrGet('src'))
        if token.type in {'html_block', 'html_inline'}:
            anchors.update(re.findall(r'(?:id|name)=[\"\x27]([^\"\x27]+)', token.content))
    return anchors, links


def main() -> int:
    paths = list(files(ROOT))
    parsed = {p.resolve(): inspect(p) for p in paths}
    errors, link_count = [], 0
    for path, (_, links) in parsed.items():
        for href in links:
            url = urlsplit(href)
            if url.scheme or url.netloc:
                continue
            link_count += 1
            target = (path.parent / unquote(url.path)).resolve() if url.path else path
            label = f'{path.relative_to(ROOT)}: {href}'
            if not target.is_relative_to(ROOT):
                errors.append(f'Link leaves repository: {label}')
            elif not target.exists():
                errors.append(f'Missing target: {label}')
            elif url.fragment and target.suffix == '.md':
                anchors = parsed.get(target, (set(), []))[0]
                if unquote(url.fragment) not in anchors:
                    errors.append(f'Missing heading: {label}')

    pairs = [(ROOT / a, ROOT / b) for a, b in [
        ('README.md', 'README.de.md'),
        ('CONTRIBUTING.md', 'CONTRIBUTING.de.md'),
        ('SECURITY.md', 'SECURITY.de.md'),
    ]]
    relatives = {p.relative_to(ROOT / 'docs' / lang)
                 for lang in ('en', 'de') for p in (ROOT / 'docs' / lang).rglob('*.md')}
    pairs.extend((ROOT / 'docs/en' / p, ROOT / 'docs/de' / p) for p in sorted(relatives))
    for a, b in pairs:
        for source, target in ((a, b), (b, a)):
            if not source.exists() or not target.exists():
                errors.append(f'Missing language counterpart: {source} / {target}')
                continue
            destinations = {(source.parent / unquote(urlsplit(h).path)).resolve()
                            for h in parsed[source.resolve()][1]
                            if not urlsplit(h).scheme and not urlsplit(h).netloc}
            if target.resolve() not in destinations:
                errors.append(f'Missing language link: {source.relative_to(ROOT)} -> {target.relative_to(ROOT)}')

    options = {o for a in build_parser()._actions for o in a.option_strings}
    for lang in ('en', 'de'):
        reference = (ROOT / f'docs/{lang}/cli-reference.md').read_text(encoding='utf-8')
        documented = set(re.findall(r'(?<![\w-])--?[a-z][a-z0-9-]*', reference))
        for option in sorted(options - documented):
            errors.append(f'{lang} CLI reference missing {option}')
        configuration = (ROOT / f'docs/{lang}/configuration.md').read_text(encoding='utf-8')
        for key in sorted(set(_META_KEYS) | set(_OPTION_KEYS)):
            if f'`{key}`' not in configuration:
                errors.append(f'{lang} configuration missing {key}')

    project_text = (ROOT / 'pyproject.toml').read_text(encoding='utf-8')
    dependency_block = re.search(r'(?ms)^dependencies\s*=\s*\[(.*?)^\]', project_text)
    project_dependencies = {
        requirement_name(spec)
        for spec in re.findall(
            r'^\s*"([^"]+)"', dependency_block.group(1) if dependency_block else '', re.M
        )
    }
    requirements_text = (ROOT / 'requirements.txt').read_text(encoding='utf-8')
    requirements_dependencies = {
        requirement_name(line.split('#', 1)[0])
        for line in requirements_text.splitlines()
        if line.split('#', 1)[0].strip()
    }
    for name in sorted(project_dependencies - requirements_dependencies):
        errors.append(f'requirements.txt missing runtime dependency {name}')
    for name in sorted(requirements_dependencies - project_dependencies):
        errors.append(f'pyproject.toml missing runtime dependency {name}')
    for error in errors:
        print(error, file=sys.stderr)
    print(f'{len(paths)} Markdown files, {link_count} local links, {len(pairs)} language pairs; {len(errors)} problems')
    return int(bool(errors))


if __name__ == '__main__':
    raise SystemExit(main())
