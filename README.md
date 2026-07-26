# Organic Trellis

> **License: AGPL-3.0-or-later** · Copyright (c) 2026 Neige-Neige
> If you distribute this software or offer it as a network service (modified or not),
> you must make the complete corresponding source available under AGPL-3.0-or-later.
> For closed-source commercial licensing, please [open an issue](../../issues).
> 本ソフトウェアを配布する、またはネットワークサービスとして提供する場合（改変の有無を問わず）、
> 対応するソースコード全体を AGPL-3.0-or-later で公開する必要があります。
> 分发本软件或将其作为网络服务提供时（无论是否修改），必须以 AGPL-3.0-or-later 公开完整的对应源代码。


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

---

## License

Copyright (c) 2026 Neige-Neige

This project is licensed under the **GNU Affero General Public License, version 3
or (at your option) any later version** (`AGPL-3.0-or-later`).
See [LICENSE](LICENSE) for the full text.

### What triggers the copyleft

AGPL is triggered by **distribution** and by **offering the software as a network
service** — not by "commercial use" as such:

- Running a copy **privately**, without distributing it and without offering it to
  others over a network → no obligation, even commercially
- **Distributing** the software, modified or not → you must provide the complete
  corresponding source under AGPL-3.0-or-later
- **Offering it as a network service**, modified or not → you must make the complete
  corresponding source available **to its users**, even though you never hand out a
  copy of the software itself. This is the clause that distinguishes AGPL from plain GPL.
- In all of the above you must **retain this copyright notice and license**

### Commercial licensing

If you want to distribute this project, or run it as a service, **without releasing your
source code**, AGPL-3.0-or-later does not permit that. A separate commercial license is
available — please [open an issue](../../issues) to discuss.

### 中文

本项目采用 **AGPL-3.0-or-later** 授权。

**触发 copyleft 的是"分发"和"以网络服务提供"，而不是"商业使用"本身：**

- 私下运行（不分发、不对外提供网络服务）→ 无义务，即使是商业环境
- **分发**本软件（无论是否修改）→ 必须以 AGPL-3.0-or-later 提供完整的对应源代码
- **作为网络服务提供**（无论是否修改）→ 必须向**使用者**公开完整的对应源代码，
  即使你从未分发过软件本体。这是 AGPL 区别于普通 GPL 的核心条款
- 以上任何情形都必须**保留原始的版权声明与授权条款**

如需在**不公开源代码**的前提下分发或提供服务，请[开 issue](../../issues) 联系作者获取商业授权。

### 日本語

本プロジェクトは **AGPL-3.0-or-later** ライセンスで公開されています。

copyleft が発動するのは「**配布**」と「**ネットワークサービスとしての提供**」であり、
「商用利用」そのものではありません。ソースコードを公開せずに配布・サービス提供を
ご希望の場合は、[issue](../../issues) にて商用ライセンスをご相談ください。
