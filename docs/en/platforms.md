# md2word platforms and evidence

[English](../en/platforms.md) | [Deutsch](../de/platforms.md)


As of 9 September 2026. “Declared” describes package metadata, “present” a local artifact, and “checked” a specified observation. These are different evidence levels.

| Environment | State | Boundary |
| --- | --- | --- |
| Python 3.9 and later | declared in `pyproject.toml` | no complete version matrix checked here |
| macOS, Python 3.14.6 | local test suite checked | not an independent target machine |
| Python 3.9.6 | recorded as tested in the earlier README | not rerun during this documentation work |
| macOS ARM64 bundle and `.pkg` | local outputs present | not freshly built or installed; public signing not established |
| macOS Intel | requires a matching build | no current test evidence from this pass |
| Windows and Linux | Python/PyInstaller paths described | neither built nor natively checked here |
| LibreOffice preview | example images from the render pass | not a Microsoft Word test |
| Microsoft Word | editable OOXML is the output target | native visual inspection of this revision remains open |

Portable Python code does not guarantee identical fonts, packaging or pagination across systems. Record concrete versions and source examples when adding evidence. See [testing evidence](../engineering/testing.md).


---

[Documentation index](README.md)
