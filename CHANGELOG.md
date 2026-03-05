# Changelog / 更新日志

All notable changes to this project will be documented in this file.
本项目的重要变更都会记录在这里。

## [0.1.0] - 2026-03-05

### Added (EN)

- Initial open-source package skeleton with `pyproject.toml`.
- Core posture engine:
  - parse `/posture` commands
  - apply one-shot posture state
  - inject system patch for next turn
  - consume state after successful upstream response
- In-memory thread-safe posture store (`InMemoryPostureStore`).
- Public exports in `organic_trellis.__init__`.
- English README and Chinese README (`README.zh-CN.md`).

### 新增（中文）

- 初始化开源包结构，包含 `pyproject.toml`。
- 增加姿态引导核心引擎：
  - 解析 `/posture` 指令
  - 设置一次性姿态状态
  - 在下一轮注入 system patch
  - 上游成功后自动消费状态
- 增加线程安全的内存存储实现（`InMemoryPostureStore`）。
- 在 `organic_trellis.__init__` 暴露公共接口。
- 提供英文 README 与中文 README（`README.zh-CN.md`）。
