# Organic Trellis（中文说明）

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

