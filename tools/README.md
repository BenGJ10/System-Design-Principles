# tools

Scripts that generate the repo's graphics. You only need them to *regenerate* diagrams; editing a `.drawio` file by hand in draw.io works too.

| Script | Output |
|---|---|
| `readme_assets.py` | `assets/banner.svg`, `assets/roadmap.svg`, `assets/framework.svg` (edit `CHAPTERS` to update roadmap status) |
| `diagrams/build.py` | `<Chapter>/diagrams/*.svg` + `*.drawio` for every chapter module in `diagrams/` |

```bash
cd tools && npm install          # icon sets: aws-icons, @tabler/icons (both MIT)
cd .. && python3 tools/diagrams/build.py               # all chapters
python3 tools/diagrams/build.py networking             # one chapter
```

Each chapter module (e.g. `diagrams/networking.py`) describes its diagrams with nodes, groups and edges. `gen.py` turns each description into two files with the same layout:

- **`.svg`**: rendered on GitHub.
- **`.drawio`**: editable source. AWS icons use draw.io's native AWS shapes; neutral icons (laptop, server, router…) are embedded as images.
