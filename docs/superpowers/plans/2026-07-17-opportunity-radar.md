# Opportunity Radar Implementation Plan

> **For agentic workers:** Execute inline task-by-task with `superpowers:executing-plans`; use `superpowers:test-driven-development` for Python behavior and `superpowers:verification-before-completion` before every commit.

**Goal:** 创建可由 Codex 与 Claude 安装的 Agent 原生产品机会研究 Skill，并提供零依赖的研究工件评分与验证工具。

**Architecture:** `skills/find-product-opportunities` 保存研究编排与按需参考资料；`src/opportunity_radar` 只实现确定性工件模型、评分、验证和 CLI。根目录 manifest 与兼容入口共享同一 Skill 真源，不引入网页、数据库、MCP 或模型运行时。

**Tech Stack:** Python 3.11+ 标准库、`unittest`、Agent Skills、Codex/Claude plugin manifest、GitHub Actions。

## Global Constraints

- 默认全球英语市场、技术型独立开发者、4–6 周 MVP、低前期成本。
- 主 Skill 最多提出三个会改变结论的问题。
- 各维度使用 0–5 分，按设计规格中的权重转换为 100 分；置信度独立。
- 运行时零第三方依赖；联网逻辑全部留给 Agent，不进入 Python 工具。
- README 和项目文档以中文为主；输出语言跟随用户。
- 只提交本仓库文件，验证后在 `main` 上提交并推送。

---

### Task 1: 仓库与插件骨架

**Files:** `.codex-plugin/plugin.json`、`.claude-plugin/plugin.json`、`.claude-plugin/marketplace.json`、`AGENTS.md`、`CLAUDE.md`、`.agents/skills`、`.claude/skills`、`LICENSE`、`README.md`、`pyproject.toml`

- [ ] 使用官方 plugin/skill scaffold 生成 `opportunity-radar` 和 `find-product-opportunities` 基础目录，不创建个人 marketplace 条目。
- [ ] 将根目录事实源与 Codex/Claude manifest 固化为 `0.1.0`，manifest 不声明 MCP、App 或 Hook。
- [ ] 配置 Python 3.11+ 包、`unittest` 测试发现和 Windows/Linux CI。
- [ ] 校验没有占位符，提交文档与骨架。

### Task 2: 研究工件模型与初始化命令

**Files:** `src/opportunity_radar/models.py`、`src/opportunity_radar/cli.py`、`src/opportunity_radar/__main__.py`、`tests/test_init.py`

- [ ] 先写测试，约束 `init --output` 生成 `brief.json`、空 `evidence.jsonl`、`candidates.json` 和报告模板，并拒绝覆盖非空目录。
- [ ] 运行目标测试，确认因接口缺失而失败。
- [ ] 实现 JSON/JSONL 读写、默认简报与初始化命令，使目标测试通过。
- [ ] 重构共享路径/时间处理并运行完整测试。

### Task 3: 评分与排序

**Files:** `src/opportunity_radar/scoring.py`、`tests/test_scoring.py`、`tests/fixtures/standard-run/candidates.json`

- [ ] 先写测试覆盖八维权重、0/5 边界、非法维度/分值、稳定排序和排序覆盖必须有理由。
- [ ] 运行目标测试并确认正确失败。
- [ ] 实现 `score --run`，计算一位小数的加权总分并写回规范排序。
- [ ] 运行评分测试与完整测试。

### Task 4: 证据与报告验证

**Files:** `src/opportunity_radar/validation.py`、`tests/test_validation.py`、`tests/fixtures/insufficient-evidence/`

- [ ] 先写测试覆盖必填字段、证据 ID 唯一、断裂引用、最终候选至少三类信号、反证检查、置信度限制、no-go 例外和报告引用。
- [ ] 运行目标测试并确认因验证器缺失而失败。
- [ ] 实现 `validate --run`，以机器可读错误码和非零退出码报告失败。
- [ ] 运行验证测试与完整测试。

### Task 5: 主 Skill、参考资料与模板

**Files:** `skills/find-product-opportunities/SKILL.md`、`skills/find-product-opportunities/agents/openai.yaml`、`skills/find-product-opportunities/references/*.md`、`skills/find-product-opportunities/assets/report-template.md`

- [ ] 写触发/eval 用例，覆盖发现机会应触发、已有网站 SEO 和已明确想法的完整验证不应误触发。
- [ ] 编写精简主流程，并将证据规范、来源回退、评分、报告与失败处理拆到一级 references。
- [ ] 固化公开源优先、三类独立信号、主动反证、no-go 和最多三问规则。
- [ ] 运行 Skill 官方快速校验和仓库元数据测试。

### Task 6: 集成验证、发布与推送

**Files:** `.github/workflows/test.yml`、`tests/test_metadata.py`、`tests/fixtures/`

- [ ] 增加标准、no-go、趋势源不可用、冲突证据、无付费数据和跨平台路径夹具。
- [ ] 运行 `python -m unittest discover -s tests -v`、编译检查、Skill 快速校验、插件官方校验和占位符扫描。
- [ ] 用当前 Agent 对一个固定研究请求做离线流程 smoke test，确认输出含 Top 3/主推荐或证据不足结论且引用可追溯。
- [ ] 检查 `git diff --staged` 只包含本仓库变更，提交 `feat: initialize opportunity radar`。
- [ ] 通过已登录 GitHub 浏览器创建空的公开 MIT 仓库 `chess99/opportunity-radar`，添加 `origin` 并推送 `main`；最后验证远端 HEAD 与本地一致。
