"""Persistencia durable local."""

from factory.state.sqlite import RunRecord, SQLiteStateStore, StateConflictError

__all__ = ["RunRecord", "SQLiteStateStore", "StateConflictError"]
