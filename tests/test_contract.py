from pathlib import Path

import pytest
from fjell_types import loads

from fjell_core import Conflict, Duplicate, copy_verified

ITEMS = loads((Path(__file__).parent.parent / "fixtures/items.json").read_text())
ENTRY = ITEMS[2]


class Slot:
    def __init__(self, value=None):
        self.value = value

    def get(self, key):
        return self.value

    def create(self, item):
        if self.value is not None:
            raise Duplicate
        self.value = item


def test_copy_retry_and_divergence():
    source = Slot(ENTRY)
    destination = Slot()
    assert copy_verified(source, destination, ENTRY.key)
    assert not copy_verified(source, destination, ENTRY.key)
    changed = ENTRY.with_fields(amountMinor=-3)
    destination.value = changed
    with pytest.raises(Conflict):
        copy_verified(source, destination, ENTRY.key)
    assert destination.value == changed and source.value == ENTRY


@pytest.mark.parametrize("value", [None, ITEMS[0]])
def test_wrong_source(value):
    dest = Slot()
    with pytest.raises(Conflict):
        copy_verified(Slot(value), dest, ENTRY.key)
    assert dest.value is None


def test_mutation_during_copy_and_unknown_write():
    source = Slot(ENTRY)

    class Changes(Slot):
        def create(self, item):
            super().create(item)
            source.value = ENTRY.with_fields(revision=2)

    dest = Changes()
    with pytest.raises(Conflict):
        copy_verified(source, dest, ENTRY.key)
    assert dest.value == ENTRY

    class Timeout(Slot):
        def create(self, item):
            super().create(item)
            raise TimeoutError

    dest = Timeout()
    with pytest.raises(TimeoutError):
        copy_verified(source, dest, ENTRY.key)
    assert dest.value == source.value
    assert not copy_verified(source, dest, ENTRY.key)
