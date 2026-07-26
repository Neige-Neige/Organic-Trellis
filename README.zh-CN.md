# Organic Trellis（中文说明）

> **License: AGPL-3.0-or-later** · Copyright (c) 2026 Neige-Neige
> If you distribute this software or offer it as a network service (modified or not),
> you must make the complete corresponding source available under AGPL-3.0-or-later.
> For closed-source commercial licensing, please [open an issue](../../issues).
> 本ソフトウェアを配布する、またはネットワークサービスとして提供する場合（改変の有無を問わず）、
> 対応するソースコード全体を AGPL-3.0-or-later で公開する必要があります。
> 分发本软件或将其作为网络服务提供时（无论是否修改），必须以 AGPL-3.0-or-later 公开完整的对应源代码。


`organic-trellis` 是一个小型、与框架无关的“单轮姿态引导”组件，适用于聊天系统。

[更新日志](./CHANGELOG.md)

它提供：

- `/posture` 指令解析
- 按用户保存的一次性姿态状态（`ttl_turns`）
- 下一轮自动注入简短 system patch
- 上游成功后自动消费状态

## 安装

```bash
pip install -e .
```

## 指令语义

默认支持：

- `/posture keep`
- `/posture closer`
- `/posture less_manual`
- `/posture more_presence`
- `/posture off`

默认行为：

- 指令到达时更新一次性状态
- 在下一次正常请求里注入短 patch
- 请求成功后消费（TTL 递减）

## 最小用法

```python
from organic_trellis import OrganicTrellisEngine

engine = OrganicTrellisEngine()
user_key = "user-123"

# 一次 posture 指令
messages = [{"role": "user", "content": "/posture closer"}]
cmd = engine.parse_command(messages)
if cmd:
    ack = engine.apply_command(user_key, cmd)
    # 将 ack 作为本地确认响应返回给客户端

# 下一轮正常请求
messages = [
    {"role": "system", "content": "base prompt"},
    {"role": "user", "content": "继续聊"},
]
used = engine.inject_patch(messages=messages, user_key=user_key, insert_at=1)
if used:
    # 上游成功后消费一次性状态
    engine.consume_after_success(user_key)
```

## FastAPI / OpenAI Proxy 接入模式

1. 先构造稳定的 `user_key`（例如 header 或 session id）。
2. 转发前先解析 posture 指令。
3. 若命中 posture 指令，直接返回本地确认响应。
4. 普通请求时将 patch 注入到 `messages`。
5. 上游成功后消费一次性状态。

## 设计边界

这个包刻意不包含以下能力：

- bridge 记忆
- 多上游路由
- warm-start 逻辑
- 各模型专属 thinking/tool 策略

目的是保持“可复用、可移植、可开源”的最小核心。

<p style="color:#6080FD;">Build with 🌊 5.3 Codex</p>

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
