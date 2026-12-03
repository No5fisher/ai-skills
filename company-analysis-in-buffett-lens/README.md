# Company Analysis in Buffett Lens · 巴菲特之眼永生之企业分析

> 献给沃伦·巴菲特（1930–2026）。巴菲特的肉体下线了，他留下的思想和眼睛上线了。

用罗伯特·海格斯特朗《巴菲特之道》的**四大信条、十二条原则**（商业、管理、财务、价值）分析一家上市公司，再用巴菲特本人的心智模型和决策启发式复核结论。最终输出 Markdown 报告和投行式 PDF。

## 它会做什么

| 信条 | 回答的问题 | 用到的工具 |
|---|---|---|
| 商业 B1–B3 | 能否看懂？经营是否稳定？十年后更强还是更弱？ | 一句话测试、下行年检验、护城河表、分层脆弱性检验 |
| 管理 M1–M3 | 资本配置是否理性？对股东是否坦诚？有没有抵制机构惯性？ | 十年现金流去向、回购价格质量、Non-GAAP 依赖度、激励结构 |
| 财务 F1–F4 | 股东真正能拿到多少？ | 所有者收益区间、Cash ROE、毛利率、一美元测试、增量回报（`compute_metrics.py`） |
| 价值 V1–V2 | 值多少钱？现在买划不划算？ | 两阶段所有者收益模型、目标回报反推、隐含回报、十年回看（`buffett_value.py`） |
| 巴菲特复核 | 巴菲特会在哪里犯错？ | 五个心智模型及其局限、八条决策启发式、致股东的一页信 |

结论只从五个标签中选一个：**值得拥有，价格合适 / 值得拥有，等待价格 / 观察 / 能力圈外 / 回避**，并附证伪条件和芒格的追问。

示例报告见 [`examples/`](examples/)：
- 麦克森（MCK）：结论"值得拥有，等待价格"，属于好生意、贵价格；
- 网易（NTES）：结论"观察"，属于便宜价格、生意不够确定。

## 目录

```
company-analysis-in-buffett-lens/
├── SKILL.md                         技能本体（Agent Skills 规范）
├── references/
│   ├── financial-lenses.md          附录 A 财务透镜 E1–E7 / A1–A7
│   ├── insurance.md                 附录 B 保险公司
│   ├── markets-and-data.md          附录 C 四市场准则与数据源
│   ├── valuation-model.md           附录 D 估值模型与参考表
│   ├── lookback-method.md           附录 E 十年回报拆解 v2.1
│   └── buffett-perspective/         巴菲特人物视角原文与 6 份调研底稿
├── scripts/                         compute_metrics.py · buffett_value.py · make_pdf.py
├── assets/input_template.json       附录 F 数据模板
├── adapters/
│   ├── chatgpt-gpt-instructions.md  备用：ChatGPT 未开放 Skills 时的自定义 GPT 指令
│   └── generic-system-prompt.md     其他 AI 的通用系统提示
├── dist/SKILL-all-in-one.md         单文件版（全部附录内联，适合上传为知识文件）
└── examples/                        MCK、网易的 Markdown 和 PDF 报告
```

## 安装

**Claude（claude.ai / Claude Desktop / Claude Code）**
```bash
# Claude Code 或 Claude Desktop
cp -r company-analysis-in-buffett-lens ~/.claude/skills/
# claude.ai：在技能（Skills）设置中上传 company-analysis-in-buffett-lens.zip（同一个 zip 也可上传到 ChatGPT Skills）
```

**ChatGPT（按 Skill 安装，首选）**

ChatGPT 的 Skills 与 Claude 使用同一套 Agent Skills（SKILL.md）开放规范，所以本技能可以原样安装，不需要改写。
1. 下载仓库根目录的 `company-analysis-in-buffett-lens.zip`（安装包，不含示例报告）。
2. 在 ChatGPT 中打开 Skills 页面（侧栏"Plugins"中的 Skills 标签；界面名称以当前版本为准），选择上传 Skill，并上传这个 zip。
3. 安装后，ChatGPT 会在你要求"用巴菲特视角分析某公司"时自动调用；也可以在对话里用 @ 点名调用。
4. 建议同时开启联网搜索和代码执行，这样能取到最新财报，三个脚本也能运行。缺哪一项，技能会按附录 K 自动降级。

适用范围：Business、Enterprise、Edu 等工作区计划已正式提供 Skills（企业管理员可能需要先在工作区设置中开启）；Free、Go、Plus、Pro 等个人计划目前是 Beta，正在逐步开放。

**Codex 及其他支持 Agent Skills 规范的工具**（如 OpenClaw）：把整个文件夹复制到该工具的 skills 目录，Codex 为 `.agents/skills/`。注意保持目录结构，SKILL.md 用相对路径引用 `references/`、`scripts/`。

**备用：ChatGPT 账号还没开放 Skills 时，用自定义 GPT**
1. 新建 GPT，把 `adapters/chatgpt-gpt-instructions.md` 的全文粘贴到 Instructions（约 2,100 字，低于 8,000 字符上限）。
2. 在 Knowledge 中上传 `dist/SKILL-all-in-one.md` 和 `scripts/` 下的三个 `.py` 文件。
3. 打开 Web Search 和 Code Interpreter & Data Analysis。

**Gemini Gems / DeepSeek / Kimi / 豆包 / 通义等不支持 Skills 的平台**：把 `adapters/generic-system-prompt.md` 粘贴为系统提示（或作为第一条消息），并尽量上传 `dist/SKILL-all-in-one.md`。

## 不同平台的能力差异与降级

| 能力 | 有 | 没有 |
|---|---|---|
| 联网 | 按附录 C 取 SEC、巨潮、披露易等数据 | 请用户上传年报；取不到的标【缺失】，不凭记忆补数字 |
| 执行 Python | 运行三个脚本，计算结果可复现 | 按公式手算，列出中间结果，标【手算】 |
| 生成文件 | 输出 PDF | 只输出 Markdown；本地运行 `python3 scripts/make_pdf.py report.md out.pdf` |

## 兼容性

| 检查项 | 结果 |
|---|---|
| frontmatter | 标准 Agent Skills 规范：`name` + `description` |
| description 长度 | 296 字符（规范上限 1024） |
| 绝对路径 / 机器绑定 | 无 |
| 平台专有工具名 | 无（只描述能力：联网、执行代码、生成文件） |
| 依赖 | Python 3.8+ 标准库；PDF 需要 `reportlab`（中文字体缺失时自动使用内置 STSong-Light） |
| 脚本自检 | 三个脚本已在干净目录中用示例数据跑通 |

## 致谢与来源

- Robert G. Hagstrom, *The Warren Buffett Way*（四大信条与十二原则）
- Berkshire Hathaway 股东信（1965–2025）与股东大会记录
- 同仓库的 [`warren-buffett-perspective`](../warren-buffett-perspective/)（人物视角），以及 A99 社群的 Buffett Owner Lens、目标回报反推、十年回报拆解方法

## 免责声明

本技能生成的内容由 AI 辅助完成，基于公开资料，不构成任何投资建议。人物视角是根据公开著作和行为做出的推断，不代表当事人观点。

*Stay in the circle, but try best to expand the circle.*
