# Organic Trellis

`organic-trellis` is a small, framework-agnostic package for one-shot posture steering in chat systems.

[简体中文说明](./README.zh-CN.md)
[Changelog](./CHANGELOG.md)

It provides:

- `/posture` command parsing
- per-user one-shot posture state (`ttl_turns`)
- optional system-patch injection for the next turn
- automatic state consumption after a successful upstream response

## Install

```bash
pip install -e .
```

## Command Semantics

Supported by default:

- `/posture keep`
- `/posture closer`
- `/posture less_manual`
- `/posture more_presence`
- `/posture off`

Default behavior:

- command updates one-shot state
- state is injected into the next request as a short system patch
- state is consumed after success

## Minimal Usage

```python
from organic_trellis import OrganicTrellisEngine

engine = OrganicTrellisEngine()
user_key = "user-123"

# incoming OpenAI-like messages
messages = [{"role": "user", "content": "/posture closer"}]
cmd = engine.parse_command(messages)
if cmd:
    ack = engine.apply_command(user_key, cmd)
    # return local ack response to client: ack

# next normal turn
messages = [
    {"role": "system", "content": "base prompt"},
    {"role": "user", "content": "Can we continue?"},
]
used = engine.inject_patch(messages=messages, user_key=user_key, insert_at=1)
if used:
    # after upstream success
    engine.consume_after_success(user_key)
```

## FastAPI/OpenAI Proxy Integration (Pattern)

1. Build a stable `user_key` (from header/session id).
2. Parse command before forwarding.
3. If posture command: return local ack response.
4. On normal requests: inject patch into `messages`.
5. After upstream success: consume one-shot state.

## Why This Package

This package intentionally excludes:

- bridge memory
- multi-provider routing
- warm-start logic
- model-specific thinking/tool policies

So it can stay reusable as an independent open-source component.

<p style="color:#608ffd;">Build with 🌊 5.3 Codex</p>
