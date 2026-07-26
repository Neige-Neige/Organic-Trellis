# Copyright (c) 2026 Neige-Neige
# SPDX-License-Identifier: AGPL-3.0-or-later
#
from __future__ import annotations

from dataclasses import dataclass
from typing import Any


Message = dict[str, Any]


@dataclass(frozen=True)
class PostureCommand:
    """Parsed chat command from the latest user message."""

    name: str
    ttl_turns: int
    raw_text: str


@dataclass(frozen=True)
class PostureState:
    """Stored one-shot steering state."""

    posture: str
    ttl_turns: int
