# md2word platforms and evidence

[English](../en/platforms.md) | [Deutsch](../de/platforms.md)


As of 9 September 2026. “Declared” describes package metadata, “present” a local artifact, and “checked” a specified observation. These are different evidence levels.

| Environment | State | Boundary |
| --- | --- | --- |
| Python 3.9–3.14 on Linux | complete suite checked in official `python:X-slim` containers; 276 passed per version | container evidence on one ARM64 Docker host, not native desktop packaging |
| macOS ARM64, Python 3.14.6 | complete local suite checked; 276 passed | development machine, not an independent target |
| macOS 26.6.2 ARM64 bundle and `.pkg` | freshly built; bundle, expanded package and isolated-volume payload execution checked | Installer receipt not exercised; package unsigned and public signing not established |
| macOS Intel | requires a matching build | no current test evidence from this pass |
| Windows | Python/PyInstaller paths described | not natively checked here |
| LibreOffice preview | example images from the render pass | not a Microsoft Word test |
| Microsoft Word 16.112.3 on macOS | representative direct and reference-based documents inspected after field updates | one application version and available local fonts |

Portable Python code does not guarantee identical fonts, packaging or pagination across systems. Record concrete versions and source examples when adding evidence. See [testing evidence](../engineering/testing.md).


---

[Documentation index](README.md)
