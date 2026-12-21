# 贡献指南

感谢你愿意参与 ZHS！本文档是贡献入口，覆盖环境准备、开发流程、质量门禁与 PR 要求。

Git / 分支 / 提交 / 发布流程的权威说明在 [docs/GIT.md](docs/GIT.md)，代码风格见 [docs/linter.md](docs/linter.md)，测试规范见 [docs/test.md](docs/test.md)，接口文档规则见 [docs/api/README.md](docs/api/README.md)。本文与上述文档冲突时，以对应专题文档为准。

---

## 1. 先讨论，再动手

- **Bug**：按 `.github/ISSUE_TEMPLATE/bug_report.yml` 开 Issue，附版本、运行命令、日志与复现步骤。
- **新功能 / 行为变更 / 新接口 / 跨模块重构**：先开 Issue（或与维护者沟通）对齐方案，再写代码。未经讨论的大改动 PR 可能被要求拆分或重做。
- **小修复**（错别字、文档、单点缺陷）可以直接提 PR，但请在描述里写清背景。

## 2. 环境准备

要求：**Python**、[uv](https://docs.astral.sh/uv/)。

```bash
# Fork 后在本地克隆自己的 fork
git clone https://github.com/<your-name>/zhs.git
cd zhs
git remote add upstream https://github.com/pjm314159/zhs.git

# 始终从 upstream/dev 切出功能分支
git fetch upstream
git switch -c fix/your-topic upstream/dev

# 安装运行 + 开发依赖
uv sync --dev
```

分支命名遵循 `<type>/<short-description>`，可用前缀：`feat/`、`fix/`、`refactor/`、`test/`、`docs/`、`chore/`。

## 3. 分支与提交

- 功能分支**从 `dev` 切出、合回 `dev`**；PR 的 base 必须是 `dev`，**不能是 `main`**。
- 提交消息遵循 [Conventional Commits](https://www.conventionalcommits.org/)：`<type>(<scope>): <description>`，破坏性变更用 `!` 或 `BREAKING CHANGE:` footer。
- 一个 PR 只做一件事；功能、测试、文档可以拆成多个提交，但**每个提交都要能独立跑绿**。
- 不要提交调试残留、无关的大范围格式化或本地配置。

## 4. 本地质量门禁

提交 PR 前必须全部通过：

```bash
uv run ruff check src/ tests/           # Lint
uv run ruff format --check src/ tests/  # 格式
uv run mypy src/ tests/                 # 类型检查（strict）
uv run pytest                           # 测试（默认跳过 integration）
```

集成测试需要真实 API 与扫码登录，按需单独执行：

```bash
uv run pytest -m integration tests/integration/
```

CI 会在 Python 3.13 / 3.15 矩阵上执行同样的检查（支持 3.13 - 3.15）；PR 必须全绿才能合并。

## 5. 代码约定（摘要）

完整规则见 [docs/linter.md](docs/linter.md)，以下是最容易踩的几条：

- **全同步代码**：禁止 `asyncio`、`async def`、`await`，延迟用 `time.sleep()`，后台任务用 `threading.Thread`。
- **日志用 loguru**：业务模块只 `from loguru import logger`，禁止自行 `logger.add()` / `logger.remove()`。
- **类型注解完整**：mypy strict，公开函数与私有方法都要标注类型。
- **异常链**：`raise ... from e`，不要丢失原始 traceback。
- **线程**：daemon 线程 + 停止标志，线程入口全捕获并 `logger.error`，禁止裸 `except: pass`。
- **敏感信息**：日志与提交中不得出现完整 cookie、token、password、apiKey。

## 6. 测试要求

- 采用 TDD：Red → Green → Refactor；修 Bug 先补一个能复现的失败用例。
- HTTP 用 `respx` Mock，时间用 `freezegun`；测试不得访问真实 API。
- 缓存测试使用 `tmp_path`，禁止写入真实的 `~/.zhs/cache/`。
- 测试数据中的账号、Cookie、学校、姓名等必须匿名化，不要贴真实抓包值。
- 新增或修改行为必须补对应测试，并说明覆盖的场景。

## 7. 接口文档（硬性要求）

只要新增或修改了智慧树接口调用，就必须同步接口文档：

1. 在 `docs/api/operations/<域>/` 下新增或更新 operation YAML；
2. 在 `docs/api/openapi.yaml` 的 `paths` 中注册路由；
3. 按 [docs/api/README.md](docs/api/README.md) 补齐 `tags`、`x-zhs-service`、`x-zhs-status`、`responses` 等字段；
4. 示例值使用 `<courseId>`、`<examId>` 这类占位符，不写真实抓包值。

**只写代码或只加一份独立说明文档，视为接口文档缺失。** `docs/api/build/` 是构建产物，不要手工修改。

## 8. PR 要求

- base 选 `dev`，head 是你的功能分支。
- 描述按 [.github/PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md) **逐段填写**，不要留空，也不要自创格式。
- 关联 Issue 用 `Closes #<issue>`；无关联 Issue 时说明原因，不要写无效的 `Closes #`。
- 自查清单逐项真实勾选，未完成的项不要勾。
- 保持改动范围小；大的改动拆成多个 PR。
- 修改 base 不会自动触发 CI，需要推空提交或手动 rerun。
- 合并由维护者执行；合并后删除功能分支。
- `git push`、开/合 PR、发布等远程操作，请先与维护者确认。

## 9. 文档与发布

- 行为、配置项、CLI 命令变更时，同步更新 `README.md`、`README_zh.md` 与 `docs/` 下相关文档。
- `CHANGELOG.md` 由 git-cliff 在发布流程中生成，**不要手工编辑**。
- 发布由维护者通过 Prepare Release 工作流完成，贡献者无需改版本号。

## 10. 隐私与安全

- 不要提交 `.env`、`config.toml`、Cookie、Token、API Key 或任何真实账号信息。
- 日志、Issue、PR 中的抓包内容必须脱敏（域名与路径可保留，ID、token、手机号等需替换为占位符）。
- 发现安全问题时不要公开开 Issue，请通过 GitHub Security Advisory 或私下联系维护者。

## 11. 评审与沟通

- 评审可能需要多轮；维护者可能要求调整设计、拆分 PR 或补充测试。
- 讨论时请给出依据（日志、复现步骤、相关代码），不要只给结论。
- 本项目使用 GPL-3.0-only，贡献代码需与该许可证兼容。

## 12. 参考文档

| 文档 | 内容 |
|------|------|
| [docs/GIT.md](docs/GIT.md) | 分支模型、Conventional Commits、PR 与发布流程 |
| [docs/linter.md](docs/linter.md) | ruff / mypy 规则与项目代码约定 |
| [docs/test.md](docs/test.md) | 测试策略、用例组织与 Mock 规范 |
| [docs/design.md](docs/design.md) | 模块设计与关键流程 |
| [docs/spec.md](docs/spec.md) | 功能规格与数据结构 |
| [docs/api/README.md](docs/api/README.md) | 接口文档结构与新增接口步骤 |
| [.github/PULL_REQUEST_TEMPLATE.md](.github/PULL_REQUEST_TEMPLATE.md) | PR 描述模板 |
