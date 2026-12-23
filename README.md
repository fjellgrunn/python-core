# Fjell core for Python

**Source preview · Python 3.11+ · Apache-2.0**

Fjell reader, store and collection contracts with a verified copy operation.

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
- Related Fjell dependencies in this language — [types](https://github.com/fjellgrunn/python-types)
- The [component guide](https://getfjell.com/core.html) compares roles across languages. The [Python integration repository](https://github.com/fjellgrunn/python) assembles the components.
- Use the checkout with Git available. Source dependencies, when present, use reviewed Git revisions. This preview has no package-registry release.

[Agent instructions](AGENTS.md) · [Playbooks](docs/playbooks.md) · [Implementation status](https://getfjell.com/languages.html#row-core)
