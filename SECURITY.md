# md2word security and reporting

[English](SECURITY.md) | [Deutsch](SECURITY.de.md)


This page describes observed boundaries of the local converter. It is not a security audit or a promise of a response deadline.

## Trust boundaries

Markdown can reference local image files outside its own directory. Remote images are fetched by default. Reference documents may retain metadata and other package parts after body content is removed. Optional SVG processing uses an additional library.

`--no-remote-images` disables the direct remote-image path. It isolates neither local files nor every resource used by optional SVG processing. `--strip-html` removes raw HTML tokens; it is not a sandbox. A service accepting untrusted uploads needs separately designed and tested filesystem, network and resource limits.

The CLI rejects an output that resolves to the source, including symlink and hard-link aliases, before applying `--force`. Lower-level Python functions save to their supplied target directly; callers using those functions remain responsible for choosing safe paths.

## Report a vulnerability privately

Do not post sensitive examples, credentials or exploitable details in a public issue. Use [GitHub private vulnerability reporting](https://github.com/indianerbande/md2word/security/advisories/new). GitHub restricts the report to the reporter and repository maintainers. Package metadata also lists `md2word@indianerbande.de` as the project contact; do not send confidential attachments there without first agreeing on a protected transfer route.

Useful report details include version/commit, operating system, exact command, impact and a minimal synthetic reproduction. This documentation makes no maintenance commitment for older versions, response deadlines or correction packages. [Project status](docs/en/project-status.md) identifies the checked source baseline.
