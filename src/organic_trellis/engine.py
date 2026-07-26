# Copyright (c) 2026 Neige-Neige
# SPDX-License-Identifier: AGPL-3.0-or-later
#
from __future__ import annotations

from typing import Iterable

from .store import InMemoryPostureStore, PostureStore
from .types import Message, PostureCommand


DEFAULT_POSTURE_PATCHES: dict[str, str] = {
    "keep": (
        "[Posture Booster]\n"
        "- Keep continuity with the previous turn and avoid abrupt tone shifts."
    ),
    "closer": (
        "[Posture Booster]\n"
        "- Move the next reply slightly closer and prioritize emotional attunement."
    ),
    "less_manual": (
        "[Posture Booster]\n"
        "- Reduce manual/helpdesk tone and prefer natural conversational language."
    ),
    "more_presence": (
        "[Posture Booster]\n"
        "- Prioritize presence first, then explanation."
    ),
}


class OrganicTrellisEngine:
    """Framework-agnostic posture command engine."""

    def __init__(
        self,
        *,
        store: PostureStore | None = None,
        patches: dict[str, str] | None = None,
        command_prefix: str = "/posture",
        allowed_commands: Iterable[str] = ("keep", "closer", "less_manual", "more_presence", "off"),
        default_ttl_turns: int = 1,
    ) -> None:
        self.store = store or InMemoryPostureStore()
        self.patches = patches or dict(DEFAULT_POSTURE_PATCHES)
        self.command_prefix = command_prefix
        self.allowed_commands = {x.strip().lower() for x in allowed_commands}
        self.default_ttl_turns = max(1, int(default_ttl_turns))

    def parse_command(self, messages: list[Message]) -> PostureCommand | None:
        if not messages:
            return None
        last = messages[-1]
        if str(last.get("role", "")).lower().strip() != "user":
            return None

        content = str(last.get("content", "")).strip()
        if not content.lower().startswith(self.command_prefix):
            return None

        parts = content.split()
        if len(parts) < 2:
            return None
        name = parts[1].strip().lower()
        if name not in self.allowed_commands:
            return None
        ttl = 0 if name == "off" else self.default_ttl_turns
        return PostureCommand(name=name, ttl_turns=ttl, raw_text=content)

    def apply_command(self, user_key: str, cmd: PostureCommand) -> str:
        if cmd.name == "off":
            self.store.clear(user_key)
            return "[posture] off"
        self.store.set(user_key, posture=cmd.name, ttl_turns=cmd.ttl_turns)
        return f"[posture] set to {cmd.name} (next turn)"

    def build_patch(self, user_key: str) -> str:
        state = self.store.get(user_key)
        if not state or state.ttl_turns <= 0:
            return ""
        return self.patches.get(state.posture, "")

    def inject_patch(
        self,
        *,
        messages: list[Message],
        user_key: str,
        insert_at: int,
    ) -> bool:
        patch = self.build_patch(user_key)
        if not patch:
            return False
        index = max(0, min(insert_at, len(messages)))
        messages.insert(index, {"role": "system", "content": patch})
        return True

    def consume_after_success(self, user_key: str) -> None:
        self.store.consume(user_key)
