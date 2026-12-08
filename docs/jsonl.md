# JSON Lines

Install `papilio-tabular[jsonl]` to read and write a Pydantic model per line.

```python
from pydantic import BaseModel

from papilio_tabular.jsonl import Jsonl


class Event(BaseModel):
    name: str
    counts: dict[str, int]


events = Jsonl(Event)
with events.iter_read("events.jsonl") as rows:
    events.write("copy.jsonl", rows)
```

Reads validate one line at a time and close the input when the context exits.
Invalid JSON, blank lines, and invalid models raise Pydantic's
`ValidationError`. Its notes include the path and one-based line number.
Writing replaces the destination after all records are written successfully.

## Async files

`iter_read_async` reads line by line with AnyIO. `write_async` accepts a
regular iterable or an async iterable.

```python
async with events.iter_read_async("events.jsonl") as rows:
    await events.write_async("copy.jsonl", rows)
```

## Dishka

Install `papilio-tabular[jsonl,dishka]`, register `JsonlProvider()` from
`papilio_tabular.jsonl.dishka`, and declare `Jsonl[Event]` in the service
constructor. Dishka keeps one handler per model at application scope.
