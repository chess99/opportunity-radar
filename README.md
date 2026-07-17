# Opportunity Radar

Opportunity Radar 是面向独立开发者的 Agent 原生产品机会研究插件。你只需要描述大致方向，Agent 会自主完成候选发散、公开证据采集、反证、评分和收敛，直接交付 Top 3 与一个主推荐。

它不提供网页，也不要求用户手工选关键词、打开 Google Trends、切换报表或把结果抄进表格。Google Trends 只是可替换的方向性信号之一；社区痛点、竞品定价、公开评论、产品目录、搜索语言和分发路径会共同参与判断。

## 适用范围

- 全球英语市场
- 微型 SaaS、AI 工具、浏览器扩展、桌面或移动工具
- 技术型独立开发者，默认 4–6 周 MVP、低前期成本
- 从模糊行业、受众、能力或技术变化中寻找产品机会

首版不覆盖纯内容站、电商、课程，也不替代已有网站 SEO 调研或成熟产品想法的完整尽调。

## 安装

在支持 GitHub 插件仓库的 Codex 或 Claude 环境中安装：

```text
/plugin install chess99/opportunity-radar
```

也可以克隆仓库后，通过根目录 `skills/`、`.agents/skills` 或 `.claude/skills` 加载项目 Skill。

## 使用

直接描述你想探索的方向，例如：

```text
我是全栈独立开发者，想面向英语市场做一个四周能上线、维护成本低的产品。帮我从建筑行业寻找机会。
```

Agent 最多补问三个会改变结论的问题，然后直接交付：

- Top 3 机会与明确主推荐
- 目标用户、痛点、切入点和 MVP
- 需求、付费、竞争与分发证据
- 反证、主要风险和 kill criteria
- 淘汰候选摘要
- 7 天低成本验证实验

证据不足时，最终结果会是 NO-GO，而不是勉强拼出三个点子。

## 可选研究工件

默认报告只在对话中返回。用户明确要求保存时，可由 Agent 运行：

```powershell
$env:PYTHONPATH='src'
python -m opportunity_radar init --output research/example
python -m opportunity_radar score --run research/example
python -m opportunity_radar validate --run research/example
```

研究目录包含 `brief.json`、`evidence.jsonl`、`candidates.json` 和 `report.md`。辅助工具不联网、不调用模型，只负责工件初始化、评分，以及候选/证据引用、最终裁决和未完成报告占位符的校验。

## 开发验证

```powershell
$env:PYTHONPATH='src'
python -m unittest discover -s tests -v
python -m compileall -q src skills/find-product-opportunities/scripts
```

项目遵循 MIT License。
