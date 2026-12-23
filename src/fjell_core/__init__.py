"""Common contracts for synchronous Fjell adapters."""

from __future__ import annotations

from typing import Protocol

from fjell_types import Item, Key


class Duplicate(Exception):
    """Create found an existing key. Nothing was overwritten."""


class Conflict(Exception):
    """A conditional write found a missing or changed snapshot."""


class Reader(Protocol):
    def get(self, key: Key) -> Item | None: ...


class Store(Reader, Protocol):
    def create(self, item: Item) -> None: ...
    def replace(self, expected: Item, replacement: Item) -> None: ...
    def remove(self, expected: Item) -> None: ...


class Collection(Store, Protocol):
    def children(
        self, kt: str, parent: Key | None, *, limit: int = 50, offset: int = 0
    ) -> list[Item]: ...


def copy_verified(source: Reader, destination: Store, key: Key) -> bool:
    """Copy one full record. True for a new copy, False for a verified retry.

    Never change the source. Use uncached, authoritative readers and a stable
    source snapshot. This function does not provide a cross-store transaction.
    """
    original = source.get(key)
    if original is None or original.key != key:
        raise Conflict
    try:
        destination.create(original)
        created = True
    except Duplicate:
        created = False
    if destination.get(key) != original or source.get(key) != original:
        raise Conflict
    return created
