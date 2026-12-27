# fjell-core · Python

Defines Python protocols for reads, conditional writes and collection access. Copy an Item to another store and verify it by reading the destination.

[Source preview 0.1.0a1](https://github.com/fjellgrunn/python-core/tree/a52f559c3d45a30109ca53cae544a382e5309e34) · [Tests](tests) · [Integration checks](docs/playbooks.md)

## Copy one record

Read a source Item by its complete key. Insert it at the destination and compare the saved value with the source. A retry with identical content should leave the destination unchanged. A conflicting value requires a separate decision.

**Public API** · `Reader`, `Store`, `Collection`, `copy_verified`

## Install in an application

Use Python 3.11 or later with Git. Run this in a virtual environment.

```sh
python -m pip install 'fjell-core @ git+https://github.com/fjellgrunn/python-core@a52f559c3d45a30109ca53cae544a382e5309e34'
```

[API reference](https://getfjell.com/core.html?language=python) · [Diagram](https://getfjell.com/diagrams.html?language=python#flow-core) · [Dependencies](https://getfjell.com/architecture.html?language=python#part-core)

## Implementation details

A reader gets one complete Item by key. A store adds create-only insert,
conditional full replacement and conditional removal. A collection adds direct-child
pagination. A copy creates at the destination and reads both sides again. An identical
retry returns false. A divergence or missing source is a conflict. A failed verification
can leave a new destination record. There is no distributed transaction or source deletion.

## Try this checkout

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
```

With two authoritative adapters in the same authorization scope, call
`copy_verified(source, target, key)`. The [integration example](https://github.com/fjellgrunn/python/blob/main/examples/journey.py)
uses the same operation for SQL, files, SDK adapters and a cached replica.

## Component boundary

- Python distribution `fjell-core` exposes `fjell_core`. See the [implementation](src/fjell_core/__init__.py) and [contract tests](tests).
- Related libraries · [types](https://github.com/fjellgrunn/python-types)
- The [component guide](https://getfjell.com/core.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-core)
