"""Errors raised by the build store."""


class StoreError(Exception):
    """A request the store refuses, or a state it cannot trust."""


class Withdrawn(StoreError):
    """The content was withdrawn at source. `unit` names the unit; `tombstones`
    holds the published reason and date of each withdrawal that applies."""

    def __init__(self, message, unit=None, tombstones=()):
        super().__init__(message)
        self.unit = unit
        self.tombstones = list(tombstones)
