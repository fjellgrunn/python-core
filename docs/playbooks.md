# Fjell core for Python playbooks

## Change the component

1. Supply two disposable stores and a key with at least two parent locations.
2. Copy it once and retry. Require true then false and exactly one destination record.
3. Change the destination under the same key. The next copy must report Conflict and leave the winner intact.
4. Change the source during verification and simulate an I/O failure. Inspect both stores before retrying.
5. Use a monotonically increasing revision if intervening changes must be detected even after an edit is undone.

## Verify in isolation

Use a clean checkout with Python 3.11+ and Git. The following commands exercise this package.

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -e '.[dev]'
python -m pytest
ruff check src tests
ruff format --check src tests
mypy src
python -m pytest --cov=fjell_core --cov-branch
python -m build
```

## Check downstream compatibility

Pin the new commit in a disposable checkout of the [Python integration repository](https://github.com/fjellgrunn/python).
Update each intervening dependent in order so all callers use one copy of each typed contract.
Re-run the account and storage exercises and compare the output with the
[shared fixture](https://github.com/fjellgrunn/graph-api/blob/main/fixtures/items.json).
Read the [cross-language playbook](https://getfjell.com/agents.html#exchange) before
changing identity, wire data or ordering. Preserve the last known working references
until downstream verification finishes. Restore those references if it fails.
