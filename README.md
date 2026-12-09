<div align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/amupouya/papilio-tabular/main/assets/logo-dark.webp">
    <img src="https://raw.githubusercontent.com/amupouya/papilio-tabular/main/assets/logo-light.webp" width="540" alt="Papilio Tabular">
  </picture>
  <h1>Papilio Tabular</h1>
  <p>Typed Excel, CSV, TSV, and JSON Lines I/O for modular Python applications.</p>
  <p>
    <a href="https://github.com/amupouya/papilio-tabular/blob/main/CHANGELOG.md"><img alt="Repository version 0.1.0" src="https://img.shields.io/badge/version-0.1.0-2051DF"></a>
    <a href="https://pypi.org/project/papilio-tabular/"><img alt="Published version on PyPI" src="https://img.shields.io/pypi/v/papilio-tabular?color=2051DF"></a>
    <a href="https://github.com/amupouya/papilio-tabular/actions/workflows/ci.yml"><img alt="CI status on main" src="https://github.com/amupouya/papilio-tabular/actions/workflows/ci.yml/badge.svg?branch=main&amp;event=push"></a>
    <a href="https://t.me/papilio_framework"><img alt="Papilio Telegram channel" src="https://img.shields.io/badge/Telegram-Papilio-26A5E4?logo=telegram&amp;logoColor=white"></a>
    <a href="https://pypi.org/project/papilio-tabular/"><img alt="Python 3.11–3.14" src="https://img.shields.io/badge/Python-3.11%E2%80%933.14-3776AB?logo=python&amp;logoColor=white"></a>
    <a href="https://github.com/amupouya/papilio-tabular/blob/main/LICENSE"><img alt="MIT license" src="https://img.shields.io/badge/license-MIT-7C3AED"></a>
  </p>
  <p>
    <a href="https://github.com/amupouya/papilio-tabular/blob/main/docs/README.md">Documentation</a> ·
    <a href="https://github.com/amupouya/papilio-tabular/releases">Releases</a> ·
    <a href="https://github.com/amupouya/papilio-tabular/blob/main/CHANGELOG.md">Changelog</a> ·
    <a href="https://github.com/amupouya/papilio-tabular/blob/main/README.fa.md">فارسی</a>
  </p>
</div>

Read and write typed records using the format you already have. Pick the
extra you need. The base import does not load file engines or a framework.

| Format | Use it for | Extra |
| --- | --- | --- |
| [Excel](https://github.com/amupouya/papilio-tabular/blob/main/docs/excel.md) | Typed sheets, streaming reads, row-level issues, multiple sheets, and templates | `excel` |
| [CSV and TSV](https://github.com/amupouya/papilio-tabular/blob/main/docs/delimited.md) | Flat typed rows, named headers, and sync/async reads and writes | `delimited` |
| [JSON Lines](https://github.com/amupouya/papilio-tabular/blob/main/docs/jsonl.md) | Nested models and line-by-line sync/async streaming with line numbers on validation errors | `jsonl` |

## Quickstart

Install the JSON Lines extra on Python 3.11–3.14.

```sh
python -m pip install 'papilio-tabular[jsonl]'
```

Save this as `example.py` and run `python example.py`. It prints `{'ok': 2}`.

```python
from pydantic import BaseModel

from papilio_tabular.jsonl import Jsonl


class Event(BaseModel):
    name: str
    counts: dict[str, int]


files = Jsonl(Event)
files.write("events.jsonl", [Event(name="import", counts={"ok": 2})])
with files.iter_read("events.jsonl") as rows:
    print(next(rows).counts)
```

See the [learning guides](https://github.com/amupouya/papilio-tabular/blob/main/docs/README.md) for all formats and optional
Dishka providers, and the [contributor guide](https://github.com/amupouya/papilio-tabular/blob/main/CONTRIBUTING.md) to verify wheels.

Powered by [Pydantic](https://docs.pydantic.dev/),
[openpyxl](https://openpyxl.readthedocs.io/),
[XlsxWriter](https://xlsxwriter.readthedocs.io/), and Python's native CSV tools.

## License

[MIT](https://github.com/amupouya/papilio-tabular/blob/main/LICENSE)
