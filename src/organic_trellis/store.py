# Copyright (c) 2026 Neige-Neige
# SPDX-License-Identifier: AGPL-3.0-or-later
#
from __future__ import annotations

import threading
from typing import Protocol

from .types import PostureState


class PostureStore(Protocol):
    def get(self, key: str) -> PostureState | None:
        ...

    def set(self, key: str, *, posture: str, ttl_turns: int) -> None:
        ...

    def consume(self, key: str) -> None:
        ...

    def clear(self, key: str) -> None:
        ...


class InMemoryPostureStore:
    """Thread-safe in-memory store for one-shot posture states."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._state: dict[str, PostureState] = {}

    def get(self, key: str) -> PostureState | None:
        with self._lock:
            return self._state.get(key)

    def set(self, key: str, *, posture: str, ttl_turns: int) -> None:
        ttl = max(0, int(ttl_turns))
        if not posture or ttl <= 0:
            self.clear(key)
            return
        with self._lock:
            self._state[key] = PostureState(posture=posture, ttl_turns=ttl)

    def consume(self, key: str) -> None:
        with self._lock:
            state = self._state.get(key)
            if not state:
                return
            ttl = state.ttl_turns - 1
            if ttl <= 0:
                self._state.pop(key, None)
            else:
                self._state[key] = PostureState(posture=state.posture, ttl_turns=ttl)

    def clear(self, key: str) -> None:
        with self._lock:
            self._state.pop(key, None)
