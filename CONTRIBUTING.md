# Contributing to md2word

[English](CONTRIBUTING.md) | [Deutsch](CONTRIBUTING.de.md)


Start with [project status](docs/en/project-status.md), the [specification](docs/engineering/specification.md) and [backlog](docs/engineering/roadmap.md). For substantial changes, first describe the problem, proposed behavior and impact on existing documents.

## Work locally

Set up the environment using the [build guide](docs/en/build-from-source.md). Keep changes focused and preserve other pending work. A conversion bug needs a minimal, sanitized Markdown source and the exact invocation.

```shell
python3 -m pytest
python3 scripts/check_documentation.py
python3 scripts/verify_examples.py
git diff --check
```

The last command applies to Git checkouts. Add visual inspection for layout changes, and a fresh build with its smoke test for packaging changes. The [test strategy](docs/engineering/testing.md) explains the limits of each check.

## Documentation and pull requests

Maintain public behavior changes in both languages. Engineering foundations have one authoritative English version under `docs/engineering/`. Examples must actually convert; label planned functionality as outstanding.

Describe the concrete problem, resulting behavior, relevant checks and remaining boundaries in the pull request. Review the entire diff. Do not commit confidential sources, credentials, local environments or unreviewed build output. AI-assisted contributions have the same understanding and verification requirements; see [working practices](docs/en/ai-assisted-development.md).

## License and security reports

The repository includes the [MIT License](LICENSE). Changes to licensing or support commitments require the project owner’s decision. Follow the confidential coordination procedure described in [security documentation](SECURITY.md) for suspected security problems.
