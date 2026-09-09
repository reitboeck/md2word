# md2word security and reporting

[English](SECURITY.md) | [Deutsch](SECURITY.de.md)


This page describes observed boundaries of the local converter. It is not a security audit or a promise of a monitored reporting channel or response deadline.

## Trust boundaries

Markdown can reference local image files outside its own directory. Remote images are fetched by default. Reference documents may retain metadata and other package parts after body content is removed. Optional SVG processing uses an additional library.

`--no-remote-images` disables the direct remote-image path. It isolates neither local files nor every resource used by optional SVG processing. `--strip-html` removes raw HTML tokens; it is not a sandbox. A service accepting untrusted uploads needs separately designed and tested filesystem, network and resource limits.

With `--force`, the target must differ from the source. Current protection does not reliably prevent overwriting the source when it is selected as the output. This finding is recorded in the [backlog](docs/engineering/roadmap.md).

## Arrange a private report

Do not post sensitive examples, credentials or exploitable details in a public issue. Package metadata lists `md2word@indianerbande.de` as the project contact. First ask that address for a suitable private reporting route, without confidential attachments. Reachability, encryption and monitoring of this address were not verified here. An enabled private GitHub reporting channel is also unverified and is not advertised as available.

Once a private route is agreed, useful report details include version/commit, operating system, exact command, impact and a minimal synthetic reproduction. This documentation makes no maintenance commitment for older versions, response deadlines or correction packages. [Project status](docs/en/project-status.md) identifies the checked source baseline.
