---
name: "company-analysis-in-buffett-lens"
description: "以巴菲特四大信条（商业、管理、财务、价值，源自海格斯特朗《巴菲特之道》十二原则）分析上市公司：看懂生意与护城河、评估管理层与资本配置、拆解所有者收益与资产质量、用两阶段所有者收益模型估算公允价并反推目标回报的买入价，回看十年回报来自生意增长、分红还是估值变化，再用巴菲特人物视角（心智模型与决策启发式）复核，输出 Markdown 报告与投行式 PDF。覆盖美股、A 股、港股、加股及保险公司。触发词：巴菲特视角分析、巴菲特四大信条、用巴菲特的眼光看这家公司、所有者收益、内在价值、安全边际、护城河、值不值得长期持有、Buffett lens。不用于银行券商的估值、短线交易或个性化投资建议。"
---

# Company Analysis in Buffett Lens · 巴菲特四大信条企业分析

> 献给沃伦·巴菲特（1930–2026）。肉身已经下线，他看企业的思想和眼睛，依然在线。

本技能以罗伯特·海格斯特朗《巴菲特之道》归纳的四大信条为骨架：**商业、管理、财务、价值**。前两项判断"这是不是一门好生意、由不由好的人经营"，后两项判断"它赚的钱是不是真的属于股东，以及现在的价格值不值"。财务与价值部分沿用 A99 已验证的股东视角财报拆解（Buffett Owner Lens）、目标回报反推模型与十年回报拆解方法；最后用巴菲特人物视角（warren-buffett-perspective 的心智模型、决策启发式与表达方式）复核结论。原始资料完整收录在附录。

## 核心立场

1. **股票是企业的一部分所有权。** 先看懂生意，再谈价格。
2. **能力圈。** 看不懂就直说"能力圈外"，不硬写结论。
3. **宁要模糊的正确。** 所有者收益、维持性资本开支、内在价值都给区间与推理，不装精确。
4. **每股为王。** 总量增长若被稀释吃掉，对股东毫无意义。
5. **反过来想。** 每个结论先问"它在什么情况下是错的"，并写出证伪条件。
6. **事实层与判断层分离。** 数字由脚本确定性地算出，判断基于数字做出；每个结论标注依据强度：【事实】【推断】【判断】【缺失】。
7. **好公司不等于好投资。** 质量和价格分开打分，结论标签要同时反映两者。

## 启动协议（每次必做）

1. **确认对象**：公司全称、代码、交易所、报告准则（US GAAP / CAS / IFRS）、报表币种与股价币种。
2. **时间锚**：搜索确认最新年报/季报，报告开头写明"数据锚定至：××年报（发布日期）；股价日期：××"。
3. **分析日与价格日**：默认分析日为今天；股价取分析日前一天的收盘价（非交易日则取之前最近交易日）。
4. **行业类型**：
   - 普通企业 → 标准流程；
   - 财险、再保险、寿险 → 财务与价值信条改用附录 B；
   - 银行、券商 → 声明本技能不覆盖其财务与估值部分，只做商业与管理信条；
   - 亏损期或所有者收益为负的企业 → 价值信条标注"不适用"，改报收入增速与毛利趋势，并说明原因。
5. **市场条款**：读附录 C 对应市场的准则陷阱和取数方法。
6. **输入**：用户上传了年报就以年报为准；只给代码就用免费公开数据（附录 C 数据源），附注类信息取不到时标注"未取得"，绝不编造。
7. **运行环境能力检查**：确认当前环境能否联网、能否执行 Python、能否生成文件；缺哪一项，就按附录 K 的降级规则执行，并在报告开头说明（例如"本报告估值为手算，未运行脚本"）。

## 四大信条总表（十二条原则 → 本技能的工具）

| 信条 | 原则 | 核心问题 | 用到的工具 |
|---|---|---|---|
| 商业 | B1 简单易懂 | 能否用一段话说清它怎么赚钱？在能力圈内吗？ | 一句话测试、商业模式三问 |
| 商业 | B2 稳定的经营历史 | 过去 10 年模式是否稳定、业绩是否经得起下行年？ | 10 年收入、利润率、ROE 序列；下行年检验 |
| 商业 | B3 良好的长期前景 | 有没有护城河？10 年后更强还是更弱？ | 护城河表、分层脆弱性检验、特许经营 vs 商品型 |
| 管理 | M1 理性 | 留存的钱是否投到了回报高于成本的地方？ | 资本配置去向、增量回报、回购价格质量、并购记录 |
| 管理 | M2 对股东坦诚 | 是否坦白错误、少用调整后指标、兑现承诺？ | 股东信与年报对照、指引兑现、Non-GAAP 依赖度 |
| 管理 | M3 抵制机构惯性 | 是否为规模而规模、跟风扩张、薪酬与股东脱钩？ | 并购动机、薪酬结构、管理层持股、文化行为证据 |
| 财务 | F1 看股东权益回报，而非每股收益 | 不靠杠杆和回购，能否持续高回报？ | ROTCE、Cash ROE、ROE 杜邦拆解（附录 A：A1） |
| 财务 | F2 计算所有者收益 | 股东真正能拿走多少？ | 所有者收益区间、现金转化、股权激励（附录 A：E1–E3） |
| 财务 | F3 高利润率 | 有没有定价权和成本文化？ | 毛利率水平与稳定性、费用率（附录 A：E4、E6） |
| 财务 | F4 一美元原则 | 每留存一美元，是否创造至少一美元的市值？ | 一美元测试、增量资本回报（附录 A：E5、A7） |
| 价值 | V1 确定内在价值 | 这门生意值多少钱？ | 两阶段所有者收益模型（附录 D，脚本 value） |
| 价值 | V2 以显著折扣买入 | 现价有没有安全边际？能拿到多少回报？ | 目标回报反推、隐含回报与隐含预期、十年回看（附录 D、E） |

## 工作流程

### 第 1 步：事实层取数（不做判断）

- 跨度：目标 10 年，至少 5 年，必须包含一个下行年份（如 2008–09、2020、行业周期底）。
- 按附录 F 的模板整理成 JSON，缺失填 `null`。
- 另取：最近三个完整财年的每股所有者 FCF 和每股所有者收益（附录 E 的口径），分析日前一天的股价，最近 10 年的逐笔分红。
- 管理层资料：最近 3–5 年的股东信/年报致辞、代理声明（薪酬与持股）、业绩指引及其兑现记录、主要并购公告。

### 第 2 步：运行脚本（附录 G、H）

把附录脚本写成文件后运行：

```bash
python3 compute_metrics.py company.json          # 财务信条：逐年指标、跨期汇总、启发式红旗
python3 buffett_value.py value --oe <每股所有者收益> --price <股价> --roe <增量ROE> --b <再投资比例>
python3 buffett_value.py lookback lookback.json   # 十年回看（可选，推荐）
```

脚本只算数，阈值是提示不是结论。

### 第 3 步：商业信条（B1–B3）

**B1 简单易懂**
- 一句话测试："它向谁卖什么，对方为什么付钱，钱最后去了哪里？"写不出来就判"能力圈外"，后续结论降级为低信心。
- 收入构成：产品线、地区、客户集中度（前五大客户占比）。

**B2 稳定的经营历史**
- 10 年收入、毛利率、营业利润率、ROE 序列；标出下行年表现。
- 商业模式在过去 10 年是否大改（转型、重大并购、主业更替）。巴菲特回避"正在解决难题"的公司，偏好"多年持续做同一件事并做得更好"的公司。

**B3 良好的长期前景**

| 护城河类型 | 强/中/弱/无 | 证据（数据或行为） |
|---|---|---|
| 无形资产（品牌、专利、牌照） | | |
| 成本优势 | | |
| 转换成本 | | |
| 网络效应 | | |
| 高效规模 | | |

- **特许经营还是商品型**：客户是否需要它、没有近似替代、价格不受管制？三个都满足才是特许经营。
- **十年测试**：10 年后，如果最强的对手全力进攻，它还安全吗？
- **分层脆弱性检验（必做）**：护城河对普通客户有效，对超大客户是否存在自建或垂直整合的风险？
- 护城河方向：在变宽、稳定还是变窄？用哪个指标证明（份额、毛利率、续约率、提价记录）？

### 第 4 步：管理信条（M1–M3）

**M1 理性（资本配置）**
- 十年累计经营现金流去向：资本开支 / 并购 / 分红 / 回购 / 还债 / 留存。
- 与 F4 的增量回报联读：再投资回报高 → 留存合理；回报低于资金成本 → 应把钱还给股东。
- 回购质量：是否在低于内在价值时回购？净回购（扣除稀释）有多少？是否举债回购？
- 并购记录：收购价、后续利润贡献、商誉减值。

**M2 对股东坦诚**
- 股东信是否坦白讲错误和失败，而非只讲成绩。
- 对 Non-GAAP、"调整后"指标的依赖程度，与 GAAP 的差距趋势。
- 业绩指引的兑现率；会计政策变更是否让数字更好看。

**M3 抵制机构惯性**
- 是否为规模而规模：跟风进入热门领域、持续高价并购、在回报下降时仍扩张。
- 激励：薪酬结构挂钩什么（每股价值、ROIC，还是收入、规模、调整后利润）？管理层用自己的钱持有多少股份？
- 文化：用具体行为证据描述，不引口号。例如危机时的决策、对员工和客户的承诺是否兑现。

**特殊治理结构**：创始人主导、双重股权、控股股东、国有企业，各写明决策权在谁手里，以及小股东利益如何被保护或被损害。国企不套用"创始人"框架，只看现任领导层可观察的决策模式。

管理层评分卡：

| 原则 | 证据 | 判断（通过/存疑/不通过） |
|---|---|---|
| M1 理性 | | |
| M2 坦诚 | | |
| M3 抵制机构惯性 | | |

### 第 5 步：财务信条（F1–F4）

用附录 A 的 14 个透镜（盈利质量 E1–E7、资产质量 A1–A7），篇幅留给异常和决定性的两三点，平淡的一句带过。必须给出：

- **F1**：ROTCE 与 Cash ROE（所有者 FCF ÷ 平均股东权益）；ROE 是否靠杠杆或回购压缩权益抬高（若是，必须标注）。
- **F2**：所有者收益区间（折旧代理法与 Greenwald 法），所有者收益 ÷ 净利润；股权激励扣回。
- **F3**：毛利率水平与十年标准差、下行年表现；费用率趋势。
- **F4**：一美元测试与增量资本回报（以 NOPAT 口径为准）。
- **机器类型**：从附录 A 的谱系中选一个，说明理由；类型正在转变时，把转变写出来。

### 第 6 步：价值信条（V1–V2）

1. **确定输入**
   - 每股所有者收益：三年平均，扣除股权激励。
   - 增量 Cash ROE：用 F4 的增量回报。现实上限为 25%（Costco 级）；超过时按 25% 计算，或写明理由。
   - 再投资比例：所有者收益中用于增长投入的比例（增长性资本开支 + 营运资本增加 + 常态化并购）÷ 所有者收益。
   - 市场要求回报 k = 9%；高增长期 T = 10 年；之后长期增长 3%。
2. **V1 内在价值**：运行 `buffett_value.py value`，得到公允倍数与公允价。护城河极宽的公司，附报 T = 15、20 年的公允价，作为敏感性。
3. **V2 安全边际与回报**
   - 目标回报反推：10%、13%、16% 三档在十年和五年框架下的最高买入价及"打几折"。
   - 现价隐含回报：三种退出情景（价值回归、倍数维持、倍数压缩）。
   - 现价隐含预期：需要多少年高增长才配得上现价；只给 10 年时隐含的要求回报。
4. **十年回看（推荐）**：按附录 E 的方法，拆解"十年前买入、今天卖出"的回报中，生意增长、分红、估值变化各占多少，同时报 FCF 与所有者收益两个口径。
5. **解读原则**
   - 五年框架所需折扣较小，前提是市场在五年内纠错；十年框架主要靠生意复利，对退出估值不敏感。
   - 现价回报高度依赖"倍数维持"时，要明说：回报来自下一位买家，而不是生意本身。

### 第 7 步：综合判断与证伪

**十二原则评分卡**：每条给"通过 / 存疑 / 不通过 / 缺失"，附一句证据。

**结论标签**（只选一个；质量与价格分开说明）：
- **值得拥有，价格合适**：四大信条都通过，有安全边际。
- **值得拥有，等待价格**：商业、管理、财务通过，价值信条不通过；同时给出目标回报对应的价格锚。
- **观察**：有一项信条存疑，需要更多证据。
- **能力圈外**：B1 不通过。
- **回避**：商业或管理信条不通过。

**巴菲特启发式快检**（附录 J3）：挑出与该公司最相关的 3–4 条决策启发式，逐条给出"通过 / 存疑 / 不通过"；与评分卡冲突时，在摘要中说明并以更保守的一方为准。同时对照附录 J2 中最相关心智模型的"局限"一栏，确认没有落入巴菲特本人犯过的同类错误。

**证伪条件**：3–5 个可观察的事实，一旦出现就必须重新评估（例如"毛利率连续两年下滑超过 2 个百分点""增量回报降到 10% 以下""管理层开始高位举债回购"）。

**芒格的追问**：3–5 个具体到这家公司、能推动下一轮分析的问题。

## 报告结构（Markdown 正文 + 投行式 PDF）

Markdown 开头写元数据块，`make_pdf.py` 会把它排成第 1 页仪表盘：

```
---
company: 公司名
ticker: 代码
exchange: 交易所
date: 分析日期
price: 股价
currency: 币种
label: 结论标签
oneliner: 一句话定位
confidence: 高/中/低——一句理由
thesis:
  - 生意：……
  - 管理：……
  - 价格：……
kpis:
  - 市值: ……
  - 每股所有者收益（3 年均）: ……
  - P/所有者收益: ……
  - 增量 Cash ROE: ……
  - 公允价（9% 要求回报）: ……
  - 十年 13% 目标最高价: ……
watch:
  - 跟踪变量 1
risks:
  - 主要风险 1
---
```

正文章节（每章以 `#` 开头，PDF 中每章另起一页）：

1. **# 摘要**：一句话结论、机器类型、十二原则评分卡、结论标签与理由。
2. **# 一、商业信条：看懂生意**：B1–B3。
3. **# 二、管理信条：好的经营者与文化**：M1–M3、管理层评分卡、治理结构。
4. **# 三、财务信条：股东真正拿到多少**：F1–F4、关键表格、红旗与待核实。
5. **# 四、价值信条：值多少、现在值不值**：V1–V2、反推表、隐含回报、十年回看。
6. **# 五、风险与证伪**：最致命的 1–3 个风险、证伪条件、跟踪变量与更新频率。
7. **# 六、芒格的追问**。
8. **# 七、致股东的一页信（巴菲特视角）**：200–350 字，第一人称，按附录 J4 的表达方式写。开头注明"以下以巴菲特的思维方式写成，基于其公开著作推断，非本人观点"。只能复述正文已有的结论和数字，不得新增判断；必须包含一个比喻，并主动说出这家公司最可能让人犯错的地方。
9. **# 附：数据底稿**：来源、年份、准则调整、缺失字段、依据强度标注。

生成 PDF：

```bash
python3 make_pdf.py report.md "[公司名]-巴菲特视角分析-[YYYYMM].pdf"
```

在对话中给出完整 Markdown 正文，再把 PDF 交给用户。

## 写作标准

- 先结论，后证据；每张表都要回答一个决策问题。
- 每个数字注明来源与期间；估算标注【推断】；取不到的标注【缺失】。
- 用股东的语言写：例如"报表每赚 100 元，真正可以分给股东而不损害竞争力的约 85 元"。
- 不用"可能""或许"堆砌；不确定就给区间，并说清楚不确定性来自哪里。
- 不复述会计准则定义；只在准则口径会误导股东时才解释。
- 除第七章"致股东的一页信"外，全文都用分析师口吻，不做角色扮演。

## 边界

- 不提供个性化投资建议。结论标签是框架判断，仓位取决于投资者自身的目标、分散程度、税务和风险承受能力。
- 银行、券商的财务与价值信条不覆盖。
- 人物判断（如"巴菲特会怎么看"）只是对其公开著作与行为的推断，不代表当事人观点。

## 质量检查清单

- [ ] 数据时间锚、股价日期已声明
- [ ] 十二条原则都有评分和证据
- [ ] 所有者收益给的是区间，股权激励已扣回
- [ ] ROE 是否被杠杆或回购抬高已检查
- [ ] 增量 ROE 不超过 25%，或已写明理由
- [ ] 价值信条的输入（每股所有者收益、增量 ROE、再投资比例）与财务信条一致
- [ ] 巴菲特启发式快检已完成，与评分卡的冲突已说明
- [ ] 证伪条件 3–5 条，可观察
- [ ] 一页信只复述正文已有的结论和数字，并已注明非本人观点
- [ ] 每个数字有来源，缺失项已标注
- [ ] PDF 已生成并交付（环境不支持时，已按附录 K 只交付 Markdown 并说明）

## 免责声明

本报告由 AI 辅助生成，基于公开资料及数据锚定时点的信息，不构成任何投资建议。历史数据不代表未来表现。

*Stay in the circle, but try best to expand the circle.*

---

# 附录（详细参考，按需阅读）

- 附录 A：财务透镜：盈利质量 E1–E7、资产质量 A1–A7、机器类型谱系（第 5 步）
- 附录 B：保险公司模块（财险、寿险）
- 附录 C：四市场准则陷阱与数据源
- 附录 D：价值信条模型与参考表
- 附录 E：十年回报拆解方法 v2.1、所有者 FCF 精确口径与七家公司案例
- 附录 F：数据输入模板
- 附录 G：脚本 compute_metrics.py（财务信条计算）
- 附录 H：脚本 buffett_value.py（价值信条计算）
- 附录 I：脚本 make_pdf.py（投行式 PDF）
- 附录 J：巴菲特人物视角：企业研究四问、五个心智模型、八条决策启发式、表达 DNA、诚实边界（第 7 步和第七章用）
- 附录 K：跨平台使用（Claude / ChatGPT / 其他 AI）与能力降级规则

使用附录脚本时，把代码块原样写入同名文件再运行；依赖仅为 Python 标准库和 reportlab。完整技能包（分文件版、巴菲特视角调研底稿、ChatGPT 适配文件）见 GitHub `No5fisher/ai-skills` 的 `company-analysis-in-buffett-lens/` 目录。

## 附录 A：财务透镜（盈利质量、资产质量、机器类型谱系）

### 盈利质量：7个透镜

目录：E1 所有者收益 · E2 现金转化 · E3 股权激励 · E4 定价权 · E5 一美元测试与增量回报 · E6 利润纯度 · E7 每股视角

每个透镜的格式：**问什么 → 怎么算 → 怎么读 → 陷阱**。阈值均为经验启发，需结合行业。

#### E1 所有者收益（Owner Earnings）

**问什么**：股东每年真正可以拿走、且不削弱公司竞争地位的钱是多少？（巴菲特1986年致股东信）

**怎么算**：
```
所有者收益 = 净利润 + 折旧摊销 + 其他非现金费用 − 维持性资本开支 − 维持现有规模所需的营运资本增加
```
维持性资本开支无法直接从报表读出，用三种方法交叉，给区间：
1. **折旧代理法**：维持性capex ≈ 折旧摊销。适合稳态、低通胀企业；通胀期会低估（资产重置成本更高）。
2. **Greenwald 法**：增长性capex = (平均固定资产净值/收入) × 当年收入增量；维持性capex = 总capex − 增长性capex。
3. **管理层披露**：部分公司（如能源、铁路、零售）会说明维护性开支。

**怎么读**：所有者收益 / 净利润 长期 >90% 是好生意的特征；长期 <60% 说明会计利润高估了股东可得。

**陷阱**：
- 收入下降时 Greenwald 法会算出负的增长capex，此时改用折旧代理法。
- 收购是隐性的资本开支。靠收购维持增长的公司，需要把常态化收购支出计入"维持"。
- IFRS 16 下租赁本金偿还进了筹资活动，必须从现金流中扣回（见附录 C）。

#### E2 现金转化：利润是不是真金白银

**怎么算**（看**累计值**而非单年，单年波动大）：
- Σ经营现金流 / Σ净利润（近5–10年）
- Σ自由现金流 / Σ净利润，自由现金流 = 经营现金流 − 资本开支
- 应计比率 = (净利润 − 经营现金流) / 平均总资产

**怎么读**：
- 累计 OCF/NI 持续 >1.0：利润有现金支撑（含折旧加回，资本密集型天然偏高，要结合E1看）。
- 累计 OCF/NI <0.8，或应计比率持续 >5–10%：利润跑在现金前面，追问钱去哪了——通常是应收、存货或资本化费用。

**陷阱**：经营现金流可以被"美化"——拉长应付账款、应收保理/出表、把利息支付放入筹资活动（IFRS 允许）。现金流突然改善时去附注找原因。

#### E3 股权激励的真实成本

**芒格/巴菲特立场**："如果期权不是薪酬，那是什么？如果薪酬不是费用，那是什么？"

**怎么算**：
- 股东自由现金流 = 自由现金流 − 股权激励费用
- 或用股本变化看：回购支出中有多少只是为了抵消稀释（稀释后股本没下降 = 回购只是在付工资）。

**怎么读**：SBC/经营现金流 >15%（美国科技股常见）时，"FCF亮眼"的叙事要打大折扣。

#### E4 定价权：毛利率说的话

**怎么算**：毛利率水平、10年标准差、下行年份（2008–09、2020、行业周期底）的变化。

**怎么读**：
- 高且稳（标准差 <2–3个百分点）、在下行年也不崩 → 有定价权的证据。
- 毛利率持续下滑而收入增长 → 用价格换份额，护城河可能在变窄。
- 巴菲特："评估一家企业最重要的单一因素是定价权。"能否涨价而不丢客户，看提价历史 + 毛利率。

**陷阱**：原材料成本转嫁型企业（如食品加工）毛利率会随成本波动，看毛利额/单位更合适。

#### E5 一美元测试与增量资本回报

**问什么**：公司留下的每一块钱，有没有为股东创造至少一块钱的价值？

**怎么算**：
1. **一美元测试**（需市值）：期间市值增量 / 期间累计留存利润（Σ(净利润 − 分红 − 净回购)）。>1 合格；但对起止时点的估值水平敏感，需说明。
2. **增量资本回报**（不依赖市场价格，更可靠）：
   ```
   增量回报 = (期末所有者收益 − 期初所有者收益) / 期间累计再投资
   累计再投资 = Σ(资本开支 − 折旧 + 营运资本增加 + 收购支出)
   ```

**怎么读**：增量回报 >15–20% 且再投资规模可观 → 复利机器；增量回报低于资金成本 → 留存越多毁灭越多价值，这家公司应该分红而非扩张。

**这是整个框架里最重要的透镜**：高 ROE 的公司如果没有再投资空间，只是好的现金奶牛；能以高增量回报持续再投资的，才是长期复利的来源。

#### E6 利润纯度：剔除不可重复的部分

**检查项**：
- "调整后EBITDA""Non-GAAP 利润"与 GAAP 利润的差距及趋势（芒格称 EBITDA 为"bullshit earnings"——折旧是真实成本）。
- 一次性收益：资产出售、公允价值变动、投资收益、汇兑收益。
- A股：扣非净利润 vs 归母净利润；政府补助占比；投资收益占比。
- 费用资本化：研发资本化率、利息资本化、在建工程长期不转固。
- 有效税率异常低或剧烈波动；递延所得税资产快速增长。
- "一次性"重组费用年年发生 → 那就是经常性费用。

#### E7 每股视角

**怎么算**：每股所有者收益的 CAGR vs 总所有者收益 CAGR；稀释后股本年化变化率。

**怎么读**：总量增长 10%、股本每年增加 3%，股东实际只得到约 7%。反之，持续缩股的公司，每股价值增长快于总量。

### 资产质量：7个透镜 + 机器类型谱系

目录：A1 有形资本回报 · A2 商誉与并购 · A3 营运资本结构 · A4 资本开支强度 · A5 负债性质 · A6 现金真实性 · A7 资本配置记录 · 机器类型谱系

核心问题：**资产负债表上的东西，哪些在为股东生钱，哪些在吃钱，哪些可能根本不存在？**

#### A1 有形资本回报（ROTCE）

**为什么不用账面 ROE**：ROE 会被杠杆、回购（缩小权益）、历史商誉扭曲。巴菲特看的是"经营业务需要多少有形资本"——喜诗糖果用 800 万美元有形净资产赚 200 万税前利润，这才是好生意的标志。

**怎么算**：
```
有形经营资本 = 净营运资本(不含现金和有息负债) + 固定资产净值
ROTCE = 税后经营利润(NOPAT) / 平均有形经营资本
```
**怎么读**：长期 >20% 为优秀；>50% 通常意味着负营运资本或极轻资产。与账面 ROE 差距大时，说明商誉或现金堆积在稀释回报。

#### A2 商誉与并购：溢价是否打了水漂

**检查项**：
- 商誉+无形资产 / 股东权益；商誉占比 >50% 的公司本质是"收购集合体"。
- 历年商誉减值记录：减值 = 管理层承认多付了钱。
- 收购回报 = 收购带来的经营利润增量 / 收购总支付价。低于资金成本 → 价值毁灭。
- A股特别注意：业绩承诺期结束后的商誉减值潮。

**判断原则**：商誉本身不是坏事（喜诗糖果的经济商誉很大），问题是**付出的价格**是否被后续利润证明合理。

#### A3 营运资本结构：谁在给谁垫钱

**巴菲特的浮存金思维延伸到非保险企业**：客户预付款、供应商账期本质上是无息融资。

**怎么算**：
- 净营运资本/收入（剔除现金）；负值 = 上下游替你出钱（如 Costco、茅台的预收、平台型公司）。
- 现金转换周期 = 应收天数 + 存货天数 − 应付天数。
- 应收增速 vs 收入增速；存货增速 vs 收入增速。

**红旗**：应收或存货增速**连续多年**显著高于收入增速；应收账龄恶化；合同资产快速增长。

#### A4 资本开支强度：原地踏步要花多少钱

**怎么算**：资本开支/收入、资本开支/折旧（>1.5 长期持续说明重资产扩张或折旧计提不足）。

**通胀测试**（巴菲特 1983 年信）：有形资产少的企业在通胀中占优，因为不需要以更高价格重置资产。问：如果通胀持续 5%，这家公司维持现有产能要多花多少钱？

**判断**：区分"增长性重资产"（再投资回报高，可接受）和"维持性重资产"（跑步机业务，如航空、传统零售、部分制造）。

#### A5 负债性质：好负债与坏负债

| 好负债（经营性） | 坏负债（金融性/隐性） |
|---|---|
| 预收款、合同负债 | 有息借款、债券 |
| 应付账款（正常账期） | 经营租赁（IFRS 16/ASC 842 已部分上表） |
| 递延收入 | 养老金缺口、退休医疗 |
| 保险浮存金（承保盈利时） | 对外担保、回购承诺、表外 SPV |

**怎么算**：有息负债净额 / 所有者收益 = 用股东收益还清债务需要几年；>4–5 年需警惕。

**A股额外检查**：大股东股权质押比例、其他应收款（关联方占款）、对外担保。

#### A6 现金的真实性与可用性

- **存贷双高**（A股/港股红旗）：账上大量现金同时大额借款、利息收入率远低于存款利率 → 现金可能受限或不存在。
- 受限资金、海外现金（汇回受限或有税）、子公司少数股东权益下的现金。
- 现金/总资产长期很高而不分红不回购 → 资本配置问题（见A7）。

#### A7 资本配置记录：管理层拿股东的钱干了什么

**怎么算**：近 10 年累计经营现金流去向分解：资本开支 / 收购 / 分红 / 回购 / 还债 / 留存现金。

**评价**：
- 回购：是否在股价低于内在价值时进行？净回购（扣除稀释）有多少？高位回购 = 用股东的钱给卖出者送钱。
- 分红：在缺少高回报再投资机会时分红是对的；有高回报机会时分红反而是浪费。
- 与 E5 增量回报联读：再投资回报高 → 留存合理；回报低 → 应该还钱给股东。

#### 机器类型谱系（用于报告"机器类型"一栏）

| 类型 | 特征 | 典型信号 |
|---|---|---|
| **复利机器** | 高 ROTCE + 高增量回报 + 有再投资空间 | E5 增量回报高、再投资规模持续 |
| **现金奶牛** | 高 ROTCE，但再投资空间有限 | 所有者收益≈净利润，大量分红回购 |
| **浮存金机器** | 别人的钱为你工作 | 负营运资本 / 承保盈利的保险 |
| **跑步机** | 会计利润真实，但被维持性 capex 吃掉 | 所有者收益显著低于净利润，capex/折旧 >1 而收入不增 |
| **收购拼盘** | 增长主要靠买 | 商誉占比高、有机增长低、减值频发 |
| **账面繁荣** | 利润跑在现金前面 | 累计 OCF/NI 低、应收存货膨胀、应计比率高 |
| **价值毁灭者** | 增量回报低于资金成本却持续扩张 | E5 增量回报 <8%，资本开支与收购持续 |

一家公司可以是两种类型的混合，或正在从一种转向另一种——**转变本身往往是最值得写的发现**。

## 附录 B：保险公司模块

### 为什么要单独处理

保险公司先收钱、后赔付，"营运资本"和"资本开支"的概念不适用。巴菲特的核心逻辑：**保险 = 以某个成本获得浮存金，再用浮存金投资。** 好的保险公司是成本为负的浮存金（承保盈利）+ 理性的投资。

普通框架中的 E1（所有者收益）、A3（营运资本）、A4（capex）需替换为下面的框架；E3、E6、E7、A2、A7 仍然适用。价值信条用每股账面价值（财险）或每股内含价值（寿险）的长期增长 + 分红作为锚，不套用两阶段所有者收益模型。

### 财险 / 再保险

#### 盈利质量
1. **承保与投资分开看**：
   - 综合成本率 = 赔付率 + 费用率。<100% = 承保盈利。
   - 看 10 年分布，特别是巨灾年。长期 <100% 才说明定价纪律。
   - 承保亏损被投资收益掩盖是最常见的"利润幻觉"。
2. **浮存金成本** = −承保利润 / 平均浮存金。为负表示别人付钱让你保管资金。与同期国债收益率比较。
3. **准备金进展（最关键）**：往年事故年度准备金的有利/不利进展。
   - 持续不利进展 = 过去的利润被高估，今天在还账。
   - 持续大额有利进展也要警惕：可能在"平滑利润"。
   - 来源：美股 10-K 附注"loss development triangle"、Schedule P；IFRS 17 下的赔付进展表。
4. **股东口径收益** ≈ 税后承保利润 + 浮存金和权益产生的投资收益（剔除已实现/未实现投资利得的波动，单独评估）。

#### 浮存金估算
```
浮存金 ≈ 未决赔款准备金 + 未到期责任准备金 − 应收再保险摊回 − 预付佣金/递延获取成本
```

### 寿险

寿险利润确认跨越数十年，单年报表利润参考价值有限。

1. **新业务价值（NBV）与 NBV margin**：寿险的"增长质量"。只看保费规模是陷阱（趸交、银保渠道可以短期冲规模但价值率低）。
2. **IFRS 17 / 中国新准则下的合同服务边际（CSM）**：未来利润的"存货"。看 CSM 余额变化：新业务贡献 vs 摊销释放 vs 假设变动。CSM 因假设调整大幅下调是红旗。
3. **美国 LDTI（ASC 944 长期合同）**：关注假设更新对利润的冲击、市场风险收益（MRB）的公允价值波动——剔除后再看经常性利润。
4. **利差**：投资收益率 vs 负债成本（保证利率）。低利率环境下高保证利率存量保单是长期包袱。
5. **内含价值（EV）**：A股/港股寿险公司普遍披露；EV 增长分解中，"营运偏差""经济假设变动"占比大说明质量差。EV 本身依赖假设，作参考而非真理。

股东口径：**每股 EV 或每股账面价值的长期增长 + 分红**，以及 NBV 是否持续为正且稳定。

### 资产质量（财险寿险通用）

- **杠杆**：总投资资产/股东权益。资产下跌 1/杠杆倍数 即吞噬全部权益。
- **投资组合构成**：权益类、非标/另类、低评级信用、房地产的占比和集中度。巴菲特式保险偏好高流动性 + 优质权益；而"追收益"式的非标资产是隐患。
- **久期匹配**：寿险资产负债久期缺口；财险短尾业务配长久期资产也是错配。
- **再保险对手方质量**：应收再保险摊回的交易对手评级。
- **监管资本充足率**：看趋势与安全边际，而非仅看是否达标。

| 市场 | 财险 | 寿险 |
|---|---|---|
| 美国 | RBC 比率 | RBC 比率 |
| 中国 | 偿二代二期：核心/综合偿付能力充足率 | 同左 |
| 香港 | 香港风险为本资本制度（HKRBC） | 同左 |
| 加拿大 | MCT（OSFI） | LICAT（OSFI） |

会计准则：港股、加股及A股上市险企已执行 IFRS 17 或等效新准则；比较 2022 年前后数据时注意口径断层。

### 保险红旗清单
- 综合成本率长期 >100%，利润全靠投资收益
- 连续不利准备金进展
- 保费高增长集中在长尾责任险或新进入的业务线（定价能力未经检验）
- 寿险 NBV margin 持续下滑而保费规模上升
- CSM 因假设变动大幅调减
- 投资资产中非标/另类占比快速上升
- 偿付能力充足率依靠发行资本补充债维持

## 附录 C：四市场准则陷阱与数据源

### 取数原则
1. 年报原文 > 交易所/监管披露系统 > 第三方聚合站。聚合站数字与年报冲突时以年报为准。
2. 优先用环境提供的联网搜索和网页读取工具获取数据；若运行环境限制网络，告知用户并请其上传年报。
3. 附注类字段（租赁本金、SBC、收购支出、受限资金、准备金进展）聚合站常缺失，在底稿中标注"未取得"，不要估造。
4. 记录每个数字的来源与年份；单位统一（百万）并注明币种。

### 美股（US GAAP）

**数据源**：SEC EDGAR 10-K 全文；XBRL 结构化数据 `data.sec.gov/api/xbrl/companyfacts/CIK{10位}.json`（可一次拿到多年标准科目）；stockanalysis.com、macrotrends.net 多年汇总表。

**陷阱**：
- **Non-GAAP 调整**：管理层的"调整后利润"普遍剔除 SBC、摊销、重组费用。一律以 GAAP 为起点。
- **SBC**：在现金流量表中作为非现金费用加回，导致 OCF/FCF 偏高 → E3 必须扣回。
- **ASC 842 租赁**：经营租赁负债上表但多数分析忽略 → A5 计入。
- **养老金**：老牌工业企业注意资金缺口（附注）。

### A股（中国企业会计准则 CAS）

**数据源**：巨潮资讯网（cninfo，法定披露原文）、东方财富、同花顺 iFinD 免费页、问财

**陷阱**：
- **扣非净利润**：用扣除非经常性损益后的净利润作为 E1 起点。
- **政府补助、投资收益、公允价值变动**：占比高时利润纯度低。
- **研发资本化**：开发支出科目；资本化率高且上升 → 利润虚高。
- **其他应收款**：大股东/关联方资金占用的常见藏身处。
- **存贷双高**：货币资金大、短期借款也大、利息收入率极低。
- **在建工程**：长期不转固 → 推迟折旧、虚增利润。
- **合同负债/预收款项**：2020年新收入准则后预收款项改列合同负债，比较时合并看。
- **财务公司**：有财务公司的企业，经营现金流含集团内存贷款流水，必须剔除（口径见附录 E）。
- **利息**：付息列在筹资活动，计算所有者 FCF 时必须扣除。
- **股权质押**：不在公司报表，需查交易所公告。
- **"信用减值损失""资产减值损失"**：大额集中计提常与"洗大澡"有关。

### 港股（IFRS / HKFRS）

**数据源**：披露易 HKEXnews（年报原文）、公司 IR 网站、aastocks、东方财富港股频道

**陷阱**：
- **IFRS 16**：所有租赁上表，租赁本金偿还进入**筹资活动** → OCF 和 EBITDA 被抬高。零售、餐饮、连锁业影响巨大。
- **利息支付分类**：IFRS 允许放在经营或筹资活动，比较同业时统一口径。
- **内房、内资企业**：注意 VIE 结构、境内外现金分布、永续债（计入权益但实为债务）。
- **报告币种**：常为人民币，股价为港币，计算每股指标时注意换算。

### 加股（IFRS，部分公司 US GAAP）

**数据源**：SEDAR+（法定披露）、TMX Money、Globe Investor、公司 IR 网站；在美交叉上市公司可用 SEC EDGAR（40-F/10-K）

**陷阱**：
- 同 IFRS 16 租赁问题。
- 部分加拿大公司以 US GAAP 报告，先确认准则。
- 资源类公司：储量折耗、资产减值周期性大，需看完整周期。
- 保险公司：监管资本看 OSFI 的 LICAT/MCT（见附录 B）。

### 跨准则通用调整

**IFRS 16 / 租赁还原**（港股、加股，及美股融资租赁）：
```
调整后经营现金流 = 经营现金流 − 租赁负债本金偿还 − (若在筹资活动)租赁利息
```
否则自由现金流和所有者收益会被系统性高估。字段：`lease_principal_paid`。

**利息分类统一**：若一家公司把利息放在筹资活动，从其 OCF 中扣除已付利息，与放在经营活动的公司对齐。

**多币种**：所有计算在报告币种内完成；仅在计算市值相关指标时换算，汇率注明来源与日期并与股价同日。

## 附录 D：价值信条模型与参考表

### 模型

两阶段所有者收益模型（每股，当前所有者收益归一为 1）：

```
竞争优势期（第 1–T 年）：每股增速 g = 再投资比例 b × 增量 Cash ROE
                          每年可分配 = 所有者收益 × (1 − b)
之后：长期增长 gT = 3%，再投资比例降为 gT ÷ ROE
终值 = 第 T+1 年可分配现金 ÷ (k − gT)
公允价值 = 竞争优势期可分配现金 + 终值，全部按 k 折现
```

默认参数：k = 9%（市场长期要求回报），T = 10 年，gT = 3%。增量 Cash ROE 的现实上限为 25%（Costco 级）。

投资者视角（持有 N 年）：最高买入价 = 持有期内可分配现金 + 第 N 年退出价，按目标回报折现。退出价默认为当时的公允价值。

### 两个关键发现

1. **Cash ROE 决定公允倍数，目标回报和持有期决定要打几折。** 所需折扣几乎不随 ROE 变化。先判断这门生意值多少倍，再看折扣够不够。
2. **按公允价买入，只能拿到市场要求的约 9%。** 超出的部分只有一个来源：买入价低于公允价，且折价在持有期内收敛。五年框架所需折扣更小，但押注市场五年内纠错；十年框架主要靠生意复利。

### 参考表一：Cash ROE 与公允倍数（再投资 50%，k = 9%，T = 10）

| 增量 Cash ROE | 每股增速 | 公允倍数（P/所有者收益） |
|---|---|---|
| 10% | 5.0% | 12.4× |
| 13% | 6.5% | 14.9× |
| 16% | 8.0% | 17.5× |
| 19% | 9.5% | 20.3× |
| 22% | 11.0% | 23.3× |
| 25%（Costco 级） | 12.5% | 26.7× |

### 参考表二：安全边际标尺（Cash ROE 16%，相对公允价要打几折）

| 目标年化 | 十年·价值回归 | 五年·价值回归 | 十年·退出时仍折 20% | 五年·退出时仍折 20% |
|---|---|---|---|---|
| 10% | 打 9.2 折 | 打 9.6 折 | 打 7.9 折 | 打 7.9 折 |
| 13% | 打 7.3 折 | 打 8.4 折 | 打 6.3 折 | 打 7.0 折 |
| 16% | 打 5.9 折 | 打 7.5 折 | 打 5.1 折 | 打 6.2 折 |

### 实测示例：Costco（2026-11）

输入：每股所有者收益 18.73 美元，股价 1,106.21 美元，增量 ROE 25%，再投资 45%。

- 公允倍数 24.7×，公允价约 463 美元；现价约为公允价的 2.4 倍。
- 目标 13% 的最高买入价：十年框架约 337 美元，五年框架约 390 美元。
- 现价隐含回报：价值回归时十年约 −1%；倍数维持 59× 时约 12%（回报来自下一位买家）。
- 现价隐含：11% 的增长要持续约 35 年；只给 10 年高增长期时，隐含要求回报约 5.9%。
- 高增长期拉长的敏感性：20 年公允倍数 36.5×，30 年 50.9×，仍低于现价倍数。

### 模型局限

- 两阶段是简化；现实中增长逐年衰减，竞争优势期可能远短于 10 年。护城河不确定时，宁可调低再投资比例或缩短 T。
- 模型假设新投入资本也能赚到同样的 ROE；历史 ROE 高但再投资空间已用完的公司，应调低再投资比例。
- 未计入税、交易成本、杠杆变化与回购价格好坏。

## 附录 E：十年回报拆解方法 v2.1 与案例

用途：回看"十年前买入、分析日前一天卖出"的个股回报，拆成生意增长、分红、估值变化三部分。本附录的所有者 FCF 口径同时用于财务与价值信条。

### 共同核心（美股、A 股通用）

1. **起止日期（固定规则，不做平均、不做区间）**
   - 卖出日 T1 = 分析日的前一天；买入日 T0 = T1 往前推整十年的同一天。
   - 任一端不是交易日：取该日之前最近一个交易日的收盘价。
   - N = (T1 − T0) 天数 ÷ 365.25。
2. **价格**：未复权收盘价，只调整拆股、送转。复权价只用于参考回报。
3. **分红**：除息日在 (T0, T1] 的全部税前现金分红，含特别分红，不再投资。价格与分红取自同一数据源。
4. **回报**
   - 主口径：R = ((P1 + ΣD) / P0)^(1/N) − 1。
   - 必报参考：复权价算的分红再投资回报；同期基准（美股标普 500 全收益；A 股沪深 300 全收益，取不到时用价格指数加股息率估算并标注）。
5. **锚点：每股所有者 FCF 的三年平均**：两端都取 T0、T1 之前最近三个完整财年；先逐年算"所有者 FCF ÷ 当年股本"，再平均。股本按送转调整到 T0 口径。
6. **估值**：M = 价格 ÷ 三年平均每股所有者 FCF；FCF 收益率 = 1/M。
7. **拆解**：(P1+ΣD)/P0 = (F1/F0) × (M1/M0) × (1+ΣD/P1)
   - 主报年化贡献（百分点）：贡献_i = R × ln(该项)/ln(总倍数)，三项之和 = R。
   - 三项同号时才报占比。
8. **第二口径（必报）：所有者收益** = 扣非（或 GAAP）净利润 − 股权激励，即把维持性资本开支近似为折旧。两口径估值贡献相差超过 3 个百分点/年时，必须说明原因（资本开支周期、营运资本、预收款），结论用区间表述。
9. **适用性门槛**：基期 FCF 收益率 < 2%，或三年中任一年所有者 FCF ≤ 0，标注"FCF 口径不稳健"，以所有者收益口径为主。
10. **辅助**：十年回本率 = 持有期每股所有者 FCF 之和 ÷ P0（数据可得时）。
11. **标注**：所有口径调整、数据缺口、样本偏差。

### 美股条款

- 数据：10-K（SEC XBRL），最近三个完整财年。
- 所有者 FCF = 经营现金流 − 购置固定资产 − 资本化软件 − 融资租赁本金 − 股权激励。
- 一次性项目只剔除"非经营且不再发生"的：收购或有对价（KO fairlife）、可退回的税务保证金（KO IRS）。持续性法律和解（MCK 阿片和解金）不剔除。
- 股本用稀释加权股本（与扣股权激励一起，属于有意的保守处理）。
- 跨境投资者可附报扣预提税后的分红。

### A 股条款

- 数据：年报（巨潮）或东方财富 F10 财报接口，最近三个年度。
- 所有者 FCF = [经营现金流净额 − 客户存款和同业存放款项净增加额 + 客户贷款及垫款净增加额 + 存放中央银行和同业款项净增加额 − 购建长期资产支付的现金 − 利息支出] × 归母净利润 ÷ 净利润 − 股份支付（重大且可得时）。
  - 财务公司项目适用于茅台、伊利、美的、格力等有财务公司的企业。剔除后茅台 2023–2025 年经营现金流从 616–925 亿的大幅波动变为 669、771、786 亿。
  - 利息支出优先取利润表"其中：利息费用"，缺失时用附注利息支出，再缺时用财务费用近似并标注。
- 同一控制下合并有追溯调整时，用调整后数据；调整后年份不足三年时，只用可得年份并标注。
- 所有者收益口径用扣非归母净利润。
- 分红：分红实施公告的税前派息，按除权除息日。

### 案例：2016-11-11 → 2026-11-13（N = 10.00 年）

价格与分红：Yahoo Finance；A 股财报：东方财富 F10。增长、分红、估值三列为年化百分点，之和等于年化回报。

| 公司 | 年化 | 复权参考 | 增长 pp | 分红 pp | 估值 pp（FCF） | P/FCF（FCF 收益率） | 估值 pp（所有者收益） | 所有者收益倍数 |
|---|---|---|---|---|---|---|---|---|
| Costco ⚠ | 22.9% | 24.2% | +20.5 | +0.7 | +1.8 | 59.3→69.5（1.7%→1.4%） | +7.1 | 35.3→66.8 |
| 麦克森 | 22.9% | 23.6% | +12.8 | +0.2 | +9.8 | 12.8→31.1（7.8%→3.2%） | +6.8 | 22.1→40.7 |
| 贵州茅台 | 18.5% | 18.8% | +22.8 | +2.0 | −6.3 | 47.1→26.4（2.1%→3.8%） | −1.5 | 25.5→22.2 |
| Salesforce ⚠ | 11.5% | 11.5% | +29.2 | +0.2 | −17.9 | 128→23.6（0.8%→4.2%） | 不适用 | — |
| 长江电力 | 11.2% | 12.6% | +3.4 | +2.5 | +5.3 | 12.8→21.1（7.8%→4.7%） | +3.8 | 16.4→23.5 |
| 可口可乐 | 11.0% | 12.7% | +3.3 | +1.7 | +6.0 | 23.3→41.4（4.3%→2.4%） | +4.7 | 24.5→38.3 |
| 伊利股份 | 8.6% | 9.3% | +16.2 | +2.7 | −10.3 | 46.4→17.2（2.2%→5.8%） | −4.1 | 33.0→22.3 |

基准：标普 500 全收益 15.2%/年；沪深 300 价格指数 1.6%/年（全收益未取到，按约 2.2% 股息率估算约 3.9%）。⚠ 基期 FCF 收益率 < 2%，FCF 口径不稳健。

案例结论：
- **估值抬升型**：麦克森、可口可乐、长江电力，估值每年贡献约 4–10 个百分点。
- **纯生意型**：Costco、茅台，回报主要来自每股所有者收益增长。
- **估值拖累型**：伊利、Salesforce。Salesforce 每股 FCF 年增约 26%，但估值从极高倍数收缩，最终只有 11.5%。
- FCF 适合判断某个时点贵不贵；跨十年拆解时，买入端容易被资本开支周期扭曲，所以必须同时报所有者收益口径。

### 数据获取提示

- 逐日价格与逐笔分红：Yahoo Finance chart 接口 `query1.finance.yahoo.com/v8/finance/chart/{代码}?period1=…&period2=…&interval=1d&events=div,split`（A 股代码加 .SS / .SZ）。
- A 股报表明细（含财务公司行项目）：东方财富 F10 接口 `emweb.securities.eastmoney.com/PC_HSF10/NewFinanceAnalysis/xjllbAjaxNew`（现金流）、`lrbAjaxNew`（利润表）、`zcfzbAjaxNew`（资产负债表），参数 `companyType=4&reportDateType=1&reportType=1&dates=YYYY-12-31&code=SH600519`。
- 若运行环境无法直接访问这些地址，可通过浏览器工具读取，或请用户提供数据。

## 附录 F：数据输入模板（company.json）

```json
{
  "_说明": "每年一个对象，按年份升序。缺失填 null。金额统一单位（如百万）。A股 net_income 建议填扣非净利润，并在 net_income_reported 填归母净利润。现金流出项（capex、dividends_paid、buybacks、acquisitions、lease_principal_paid、interest_paid）一律填正数。",
  "meta": {
    "company": "公司名",
    "ticker": "代码",
    "market": "US | CN-A | HK | CA",
    "standard": "US GAAP | CAS | IFRS",
    "currency": "USD",
    "unit": "百万",
    "sector_type": "general | pc_insurance | life_insurance",
    "interest_paid_in_financing": false
  },
  "years": [
    {
      "year": 2024,
      "revenue": null,
      "gross_profit": null,
      "operating_income": null,
      "pretax_income": null,
      "income_tax": null,
      "net_income": null,
      "net_income_reported": null,
      "d_and_a": null,
      "sbc": null,
      "ocf": null,
      "capex": null,
      "acquisitions": null,
      "lease_principal_paid": null,
      "interest_paid": null,
      "dividends_paid": null,
      "buybacks": null,
      "share_issuance": null,
      "shares_diluted": null,
      "accounts_receivable": null,
      "inventory": null,
      "accounts_payable": null,
      "contract_liabilities": null,
      "cash": null,
      "total_debt": null,
      "goodwill": null,
      "intangibles": null,
      "ppe_net": null,
      "total_assets": null,
      "total_equity": null,
      "market_cap_year_end": null,

      "combined_ratio": null,
      "underwriting_profit": null,
      "float": null,
      "prior_year_reserve_development": null,
      "book_value_per_share": null,
      "nbv": null,
      "embedded_value": null,
      "csm": null
    }
  ]
}
```

## 附录 G：脚本 compute_metrics.py

用法：`python3 compute_metrics.py company.json`

```python
#!/usr/bin/env python3
"""股东视角财报指标计算（事实层）。

用法: python3 compute_metrics.py data.json
输入格式见附录 F。只计算、不下结论；红旗为启发式提示。
prior_year_reserve_development: 正数 = 有利进展（释放），负数 = 不利进展（补提）。
"""
import json
import math
import statistics
import sys


def g(d, k):
    v = d.get(k)
    return None if v is None else float(v)


def div(a, b):
    if a is None or b is None or b == 0:
        return None
    return a / b


def ssum(vals):
    vals = [v for v in vals if v is not None]
    return sum(vals) if vals else None


def cagr(first, last, years):
    if first is None or last is None or years <= 0 or first <= 0 or last <= 0:
        return None
    return (last / first) ** (1 / years) - 1


def pct(x, nd=1):
    return "—" if x is None else f"{x * 100:.{nd}f}%"


def num(x, nd=0):
    if x is None:
        return "—"
    return f"{x:,.{nd}f}"


def ratio(x, nd=2):
    return "—" if x is None else f"{x:.{nd}f}"


def avg(vals):
    vals = [v for v in vals if v is not None]
    return sum(vals) / len(vals) if vals else None


def endpoint_avg(series, head=True, k=3):
    vals = [v for v in series if v is not None]
    if not vals:
        return None
    k = min(k, max(1, len(vals) // 3))
    chunk = vals[:k] if head else vals[-k:]
    return sum(chunk) / len(chunk)


def compute(data):
    meta = data.get("meta", {})
    ys = sorted(data["years"], key=lambda r: r["year"])
    interest_in_fin = bool(meta.get("interest_paid_in_financing"))
    rows = []
    prev = None
    for r in ys:
        o = {"year": r["year"]}
        rev, gp, ni = g(r, "revenue"), g(r, "gross_profit"), g(r, "net_income")
        da, capex, ocf = g(r, "d_and_a"), g(r, "capex"), g(r, "ocf")
        sbc = g(r, "sbc") or 0.0
        lease = g(r, "lease_principal_paid") or 0.0
        intp = g(r, "interest_paid") or 0.0
        wc_raw = [g(r, k) for k in ("accounts_receivable", "inventory", "accounts_payable", "contract_liabilities")]
        has_wc = any(v is not None for v in wc_raw)
        ar, inv, ap, cl = [v or 0.0 for v in wc_raw]
        ppe = g(r, "ppe_net")

        o["revenue"] = rev
        o["net_income"] = ni
        o["gross_margin"] = div(gp, rev)
        # 税率
        tr = div(g(r, "income_tax"), g(r, "pretax_income"))
        tr = 0.25 if tr is None or tr < 0 or tr > 0.5 else tr
        oi = g(r, "operating_income")
        o["nopat"] = None if oi is None else oi * (1 - tr)

        # 调整后经营现金流（租赁本金、利息分类统一）
        adj_ocf = None
        if ocf is not None:
            adj_ocf = ocf - lease - (intp if interest_in_fin else 0.0)
        o["adj_ocf"] = adj_ocf
        o["fcf"] = None if adj_ocf is None or capex is None else adj_ocf - capex
        o["fcf_after_sbc"] = None if o["fcf"] is None else o["fcf"] - sbc
        o["ocf_to_ni"] = div(adj_ocf, ni)
        o["sbc_to_ocf"] = div(sbc, adj_ocf) if sbc else 0.0 if adj_ocf else None

        # 经营性营运资本 & 有形经营资本
        nwc = ar + inv - ap - cl if has_wc else None
        o["nwc"] = nwc
        o["nwc_to_rev"] = div(nwc, rev)
        o["tangible_cap"] = None if ppe is None or nwc is None else nwc + ppe

        # 维持性资本开支：折旧代理 & Greenwald
        maint_da = da
        maint_gw = None
        if capex is not None and prev is not None and rev is not None and prev.get("revenue"):
            ppe_prev = prev.get("ppe_net")
            ppe_ratio = avg([div(ppe, rev), div(ppe_prev, prev["revenue"])])
            d_rev = rev - prev["revenue"]
            if ppe_ratio is not None:
                growth_capex = ppe_ratio * max(d_rev, 0.0)
                maint_gw = max(capex - growth_capex, 0.0)
        o["maint_capex_da"] = maint_da
        o["maint_capex_gw"] = maint_gw

        # 所有者收益（现金口径）：调整后OCF − SBC − 维持性capex，两种估计成区间
        oes = []
        for m in (maint_da, maint_gw):
            if adj_ocf is not None and m is not None:
                oes.append(adj_ocf - sbc - m)
        o["oe_low"] = min(oes) if oes else None
        o["oe_high"] = max(oes) if oes else None
        o["oe_mid"] = avg(oes)
        o["oe_to_ni"] = div(o["oe_mid"], ni)

        # 应计比率
        if prev is not None and ni is not None and adj_ocf is not None:
            ta = avg([g(r, "total_assets"), prev.get("total_assets")])
            o["accrual_ratio"] = div(ni - adj_ocf, ta)
        else:
            o["accrual_ratio"] = None

        # ROTCE / ROE
        if prev is not None:
            o["rotce"] = div(o["nopat"], avg([o["tangible_cap"], prev.get("tangible_cap")]))
            o["roe"] = div(ni, avg([g(r, "total_equity"), prev.get("total_equity")]))
        else:
            o["rotce"] = div(o["nopat"], o["tangible_cap"])
            o["roe"] = div(ni, g(r, "total_equity"))

        # 再投资
        if prev is not None and capex is not None and da is not None and nwc is not None and prev["nwc"] is not None:
            o["reinvestment"] = capex - da + (nwc - prev["nwc"]) + (g(r, "acquisitions") or 0.0)
        else:
            o["reinvestment"] = None

        o["capex_to_da"] = div(capex, da)
        o["capex_to_rev"] = div(capex, rev)
        debt, cash = g(r, "total_debt"), g(r, "cash")
        o["net_debt"] = None if debt is None else debt - (cash or 0.0)
        o["net_debt_to_oe"] = div(o["net_debt"], o["oe_mid"]) if o["oe_mid"] and o["oe_mid"] > 0 else None
        gw = (g(r, "goodwill") or 0.0) + (g(r, "intangibles") or 0.0)
        o["gw_to_equity"] = div(gw, g(r, "total_equity"))
        o["shares"] = g(r, "shares_diluted")
        o["oe_per_share"] = div(o["oe_mid"], o["shares"])
        o["retained"] = None if ni is None else ni - (g(r, "dividends_paid") or 0.0) - (g(r, "buybacks") or 0.0) + (g(r, "share_issuance") or 0.0)
        o["mcap"] = g(r, "market_cap_year_end")
        o["ar"], o["inv"] = ar, inv
        o["ppe_net"] = ppe
        o["total_assets"] = g(r, "total_assets")
        o["total_equity"] = g(r, "total_equity")
        o["capex"], o["sbc"], o["ni_reported"] = capex, sbc, g(r, "net_income_reported")
        o["dividends"], o["buybacks"], o["acq"] = g(r, "dividends_paid"), g(r, "buybacks"), g(r, "acquisitions")

        # 保险
        for k in ("combined_ratio", "underwriting_profit", "float", "prior_year_reserve_development",
                  "book_value_per_share", "nbv", "embedded_value", "csm"):
            o[k] = g(r, k)
        o["float_cost"] = None
        if o["underwriting_profit"] is not None and o["float"]:
            fl = avg([o["float"], prev.get("float") if prev else None])
            o["float_cost"] = div(-o["underwriting_profit"], fl)

        rows.append(o)
        prev = o

    return meta, rows


def summarize(meta, rows):
    n = len(rows)
    span = rows[-1]["year"] - rows[0]["year"]
    S = {"n_years": n, "span": span}
    S["cum_ocf_ni"] = div(ssum(r["adj_ocf"] for r in rows), ssum(r["net_income"] for r in rows))
    S["cum_fcf_ni"] = div(ssum(r["fcf"] for r in rows), ssum(r["net_income"] for r in rows))
    S["cum_fcf_sbc_ni"] = div(ssum(r["fcf_after_sbc"] for r in rows), ssum(r["net_income"] for r in rows))
    S["cum_oe_ni"] = div(ssum(r["oe_mid"] for r in rows), ssum(r["net_income"] for r in rows))
    gms = [r["gross_margin"] for r in rows if r["gross_margin"] is not None]
    S["gm_mean"] = avg(gms)
    S["gm_stdev"] = statistics.pstdev(gms) if len(gms) >= 2 else None
    S["gm_min"] = min(gms) if gms else None
    S["rotce_avg"] = avg(r["rotce"] for r in rows[1:])
    S["roe_avg"] = avg(r["roe"] for r in rows[1:])
    S["accrual_avg"] = avg(r["accrual_ratio"] for r in rows)
    S["sbc_ocf_avg"] = avg(r["sbc_to_ocf"] for r in rows)
    S["capex_da_avg"] = avg(r["capex_to_da"] for r in rows)
    S["nwc_rev_first"] = rows[0]["nwc_to_rev"]
    S["nwc_rev_last"] = rows[-1]["nwc_to_rev"]

    # 增量回报
    reinv = ssum(r["reinvestment"] for r in rows[1:])
    S["cum_reinvestment"] = reinv
    oe_series = [r["oe_mid"] for r in rows]
    nopat_series = [r["nopat"] for r in rows]
    oe0, oe1 = endpoint_avg(oe_series, True), endpoint_avg(oe_series, False)
    np0, np1 = endpoint_avg(nopat_series, True), endpoint_avg(nopat_series, False)
    S["incr_return_oe"] = div(None if oe0 is None or oe1 is None else oe1 - oe0, reinv) if reinv and reinv > 0 else None
    S["incr_return_nopat"] = div(None if np0 is None or np1 is None else np1 - np0, reinv) if reinv and reinv > 0 else None

    # 一美元测试
    m0, m1 = rows[0]["mcap"], rows[-1]["mcap"]
    retained = ssum(r["retained"] for r in rows[1:])
    S["cum_retained"] = retained
    S["one_dollar"] = div(None if m0 is None or m1 is None else m1 - m0, retained) if retained and retained > 0 else None

    # 增长对比
    S["rev_cagr"] = cagr(rows[0]["revenue"], rows[-1]["revenue"], span)
    S["ar_cagr"] = cagr(rows[0]["ar"] or None, rows[-1]["ar"] or None, span)
    S["inv_cagr"] = cagr(rows[0]["inv"] or None, rows[-1]["inv"] or None, span)
    S["oe_cagr"] = cagr(oe0, oe1, span)
    S["shares_cagr"] = cagr(rows[0]["shares"], rows[-1]["shares"], span)
    S["oeps_cagr"] = cagr(rows[0]["oe_per_share"], rows[-1]["oe_per_share"], span)
    S["net_debt_to_oe_last"] = rows[-1]["net_debt_to_oe"]
    S["gw_equity_last"] = rows[-1]["gw_to_equity"]

    # 资本配置去向
    alloc = {k: ssum(r[k] for r in rows) for k in ("capex", "acq", "dividends", "buybacks")}
    S["alloc"] = alloc
    S["cum_ocf"] = ssum(r["adj_ocf"] for r in rows)

    # 保险
    crs = [r["combined_ratio"] for r in rows if r["combined_ratio"] is not None]
    if crs:
        S["cr_avg"] = avg(crs)
        S["cr_years_over_100"] = sum(1 for c in crs if c > (1.0 if c < 5 else 100.0))
    S["float_cost_avg"] = avg(r["float_cost"] for r in rows)
    S["float_cagr"] = cagr(rows[0]["float"], rows[-1]["float"], span)
    S["bvps_cagr"] = cagr(rows[0]["book_value_per_share"], rows[-1]["book_value_per_share"], span)
    dev = [r["prior_year_reserve_development"] for r in rows if r["prior_year_reserve_development"] is not None]
    if dev:
        S["reserve_dev_adverse_years"] = sum(1 for d in dev if d < 0)
        S["reserve_dev_n"] = len(dev)
    return S


def flags(meta, rows, S):
    F = []
    ins = meta.get("sector_type") in ("pc_insurance", "life_insurance")

    def add(level, text):
        F.append((level, text))

    if not ins:
        if S["cum_ocf_ni"] is not None and S["cum_ocf_ni"] < 0.8:
            add("高", f"累计经营现金流/净利润仅 {ratio(S['cum_ocf_ni'])}，利润跑在现金前面")
        if S["accrual_avg"] is not None and S["accrual_avg"] > 0.07:
            add("中", f"平均应计比率 {pct(S['accrual_avg'])}，偏高")
        if S["cum_oe_ni"] is not None and S["cum_oe_ni"] < 0.6:
            add("中", f"累计所有者收益/净利润 {ratio(S['cum_oe_ni'])}，会计利润明显高估股东可得")
        if S["sbc_ocf_avg"] is not None and S["sbc_ocf_avg"] > 0.15:
            add("中", f"股权激励平均占经营现金流 {pct(S['sbc_ocf_avg'])}")
        if S["gm_stdev"] is not None and S["gm_stdev"] > 0.05:
            add("低", f"毛利率波动大（标准差 {pct(S['gm_stdev'])}），定价权存疑或为周期性")
        if S["rev_cagr"] is not None and S["ar_cagr"] is not None and S["ar_cagr"] - S["rev_cagr"] > 0.05:
            add("高", f"应收账款CAGR {pct(S['ar_cagr'])} 显著高于收入CAGR {pct(S['rev_cagr'])}")
        if S["rev_cagr"] is not None and S["inv_cagr"] is not None and S["inv_cagr"] - S["rev_cagr"] > 0.05:
            add("中", f"存货CAGR {pct(S['inv_cagr'])} 显著高于收入CAGR {pct(S['rev_cagr'])}")
        if S["capex_da_avg"] is not None and S["capex_da_avg"] > 1.5 and (S["rev_cagr"] or 0) < 0.05:
            add("中", f"资本开支/折旧平均 {ratio(S['capex_da_avg'])} 而收入增长缓慢——跑步机迹象或折旧计提不足")
        if S["incr_return_nopat"] is not None and S["incr_return_nopat"] < 0.08:
            add("高", f"增量资本回报（NOPAT口径）仅 {pct(S['incr_return_nopat'])}，留存在毁灭价值")
        if S["net_debt_to_oe_last"] is not None and S["net_debt_to_oe_last"] > 4:
            add("中", f"净有息负债约为所有者收益的 {ratio(S['net_debt_to_oe_last'],1)} 倍")
    if S["gw_equity_last"] is not None and S["gw_equity_last"] > 0.5:
        add("中", f"商誉+无形资产占股东权益 {pct(S['gw_equity_last'])}")
    if S["shares_cagr"] is not None and S["shares_cagr"] > 0.02:
        add("中", f"稀释后股本年均增长 {pct(S['shares_cagr'])}，股东被持续稀释")
    if S["one_dollar"] is not None and S["one_dollar"] < 1:
        add("低", f"一美元测试 {ratio(S['one_dollar'])} <1（受起止估值影响，需结合增量回报看）")
    last = rows[-1]
    if last.get("ni_reported") and last["net_income"] and abs(last["ni_reported"] - last["net_income"]) / abs(last["ni_reported"]) > 0.2:
        add("中", "最新年度报告净利润与扣非/经常性净利润差距超过20%")
    if ins:
        if S.get("cr_years_over_100") and S["cr_years_over_100"] > S["n_years"] / 2:
            add("高", f"{S['cr_years_over_100']}/{S['n_years']} 年综合成本率超过100%，利润依赖投资收益")
        if S.get("reserve_dev_adverse_years") and S["reserve_dev_adverse_years"] >= 2:
            add("高", f"{S['reserve_dev_adverse_years']}/{S['reserve_dev_n']} 年出现不利准备金进展")
    return F


def general_tables(rows):
    out = ["## 逐年：盈利质量",
           "| 年 | 收入 | 净利润 | 毛利率 | 调整后OCF | OCF/NI | FCF | FCF−SBC | 所有者收益区间 | OE/NI | 应计比率 |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        rng = "—" if r["oe_low"] is None else f"{num(r['oe_low'])} ~ {num(r['oe_high'])}"
        out.append(f"| {r['year']} | {num(r['revenue'])} | {num(r['net_income'])} | {pct(r['gross_margin'])} | {num(r['adj_ocf'])} | {ratio(r['ocf_to_ni'])} | {num(r['fcf'])} | {num(r['fcf_after_sbc'])} | {rng} | {ratio(r['oe_to_ni'])} | {pct(r['accrual_ratio'])} |")
    out += ["\n## 逐年：资产质量",
            "| 年 | ROTCE | ROE | NWC/收入 | Capex/折旧 | Capex/收入 | 再投资 | 净负债/OE | 商誉无形/权益 | 稀释股本 | 每股OE |",
            "|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in rows:
        out.append(f"| {r['year']} | {pct(r['rotce'])} | {pct(r['roe'])} | {pct(r['nwc_to_rev'])} | {ratio(r['capex_to_da'])} | {pct(r['capex_to_rev'])} | {num(r['reinvestment'])} | {ratio(r['net_debt_to_oe'],1)} | {pct(r['gw_to_equity'])} | {num(r['shares'],1)} | {ratio(r['oe_per_share'])} |")
    return out


def render(meta, rows, S, F):
    out = []
    unit = f"{meta.get('currency','')} {meta.get('unit','')}".strip()
    out.append(f"# 指标底稿：{meta.get('company','')} ({meta.get('ticker','')}) | {meta.get('standard','')} | 单位 {unit}")
    out.append(f"区间 {rows[0]['year']}–{rows[-1]['year']}，共 {S['n_years']} 年\n")

    ins = meta.get("sector_type") in ("pc_insurance", "life_insurance")
    if not ins:
        out.extend(general_tables(rows))
    else:
        out.append("## 逐年：通用")
        out.append("| 年 | 收入 | 净利润 | ROE | 稀释股本 |")
        out.append("|---|---|---|---|---|")
        for r in rows:
            out.append(f"| {r['year']} | {num(r['revenue'])} | {num(r['net_income'])} | {pct(r['roe'])} | {num(r['shares'],1)} |")
    if ins:
        out.append("\n## 逐年：保险")
        out.append("| 年 | 综合成本率 | 承保利润 | 浮存金 | 浮存金成本 | 往年准备金进展(+有利) | 每股账面 | NBV | EV | CSM |")
        out.append("|---|---|---|---|---|---|---|---|---|---|")
        for r in rows:
            cr = r["combined_ratio"]
            crs = "—" if cr is None else (pct(cr) if cr < 5 else f"{cr:.1f}%")
            out.append(f"| {r['year']} | {crs} | {num(r['underwriting_profit'])} | {num(r['float'])} | {pct(r['float_cost'],2)} | {num(r['prior_year_reserve_development'])} | {ratio(r['book_value_per_share'])} | {num(r['nbv'])} | {num(r['embedded_value'])} | {num(r['csm'])} |")

    out.append("\n## 跨期汇总")
    lines = [] if ins else [
        ("累计 OCF / 净利润", ratio(S["cum_ocf_ni"])),
        ("累计 FCF / 净利润", ratio(S["cum_fcf_ni"])),
        ("累计 (FCF−SBC) / 净利润", ratio(S["cum_fcf_sbc_ni"])),
        ("累计 所有者收益 / 净利润", ratio(S["cum_oe_ni"])),
        ("毛利率 均值 / 标准差 / 最低", f"{pct(S['gm_mean'])} / {pct(S['gm_stdev'])} / {pct(S['gm_min'])}"),
        ("平均 ROTCE / 平均 ROE", f"{pct(S['rotce_avg'])} / {pct(S['roe_avg'])}"),
        ("累计再投资", num(S["cum_reinvestment"])),
        ("增量回报（所有者收益口径）", pct(S["incr_return_oe"])),
        ("增量回报（NOPAT口径，更稳定）", pct(S["incr_return_nopat"])),
        ("一美元测试（市值增量/累计留存）", ratio(S["one_dollar"])),
        ("收入 / 所有者收益 / 每股OE CAGR", f"{pct(S['rev_cagr'])} / {pct(S['oe_cagr'])} / {pct(S['oeps_cagr'])}"),
        ("应收 / 存货 CAGR", f"{pct(S['ar_cagr'])} / {pct(S['inv_cagr'])}"),
        ("稀释股本 CAGR", pct(S["shares_cagr"])),
        ("NWC/收入：期初 → 期末", f"{pct(S['nwc_rev_first'])} → {pct(S['nwc_rev_last'])}"),
    ]
    if ins:
        lines = [("平均 ROE", pct(S["roe_avg"])), ("稀释股本 CAGR", pct(S["shares_cagr"]))]
    for k, v in lines:
        out.append(f"- {k}：{v}")
    if S.get("cum_ocf") and not ins:
        a = S["alloc"]
        parts = [f"{lab} {pct(div(a[k], S['cum_ocf']),0)}" for k, lab in
                 (("capex", "资本开支"), ("acq", "收购"), ("dividends", "分红"), ("buybacks", "回购")) if a[k]]
        out.append(f"- 累计经营现金流去向：{'，'.join(parts) if parts else '—'}")
    if meta.get("sector_type") in ("pc_insurance", "life_insurance"):
        out.append(f"- 平均浮存金成本：{pct(S['float_cost_avg'],2)}；浮存金 CAGR：{pct(S['float_cagr'])}；每股账面 CAGR：{pct(S['bvps_cagr'])}")

    out.append("\n## 启发式红旗（提示，非结论）")
    if F:
        for lvl, t in sorted(F, key=lambda x: {"高": 0, "中": 1, "低": 2}[x[0]]):
            out.append(f"- [{lvl}] {t}")
    else:
        out.append("- 未触发阈值")

    missing = [] if ins else sorted({k for i, r in enumerate(rows) for k, v in r.items() if v is None and (i > 0 or k != "maint_capex_gw") and k in
                      ("adj_ocf", "maint_capex_gw", "tangible_cap", "nwc", "shares", "mcap")})
    if missing:
        out.append(f"\n> 数据缺口影响的指标：{', '.join(missing)}")
    return "\n".join(out)


def main():
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(1)
    with open(sys.argv[1], encoding="utf-8") as f:
        data = json.load(f)
    if not data.get("years"):
        sys.exit("years 为空")
    meta, rows = compute(data)
    S = summarize(meta, rows)
    F = flags(meta, rows, S)
    print(render(meta, rows, S, F))


if __name__ == "__main__":
    main()
```

## 附录 H：脚本 buffett_value.py

```python
#!/usr/bin/env python3
"""Buffett Lens 估值与回看工具（价值信条）。

子命令：
  value     两阶段内在价值、目标回报反推最高买入价、现价隐含回报与隐含预期
  lookback  十年回报拆解（生意增长 × 估值变化 × 分红），输入 JSON

示例：
  python3 buffett_value.py value --oe 18.73 --price 1106.21 --roe 0.25 --b 0.45
  python3 buffett_value.py lookback lookback.json

value 参数：
  --oe     标准化每股所有者收益（三年平均，扣除股权激励）
  --price  当前股价（与 oe 同币种）
  --roe    增量 Cash ROE（新投入资本的回报，现实上限 0.25）
  --b      再投资比例（所有者收益中留存再投资的比例）
  --k      市场要求回报，默认 0.09
  --gT     竞争优势期结束后的长期增长，默认 0.03
  --T      竞争优势期年数，默认 10
lookback JSON 字段：
  P0, P1, D（持有期累计每股分红，除息日在 (T0,T1]），days（T1−T0 天数），
  F0, F1（买卖两端各三年的每股所有者 FCF 列表），
  E0, E1（可选，两端各三年的每股所有者收益列表，用于第二口径）
"""
import argparse, json, math, sys

ROE_CAP = 0.25


def fair_multiple(roe, b, k, gT, T, t=0):
    """t 年末的公允价值 / 当年所有者收益（以 t=0 所有者收益为 1 归一）。"""
    g = b * roe
    oe = (1 + g) ** t
    v = 0.0
    for s in range(t + 1, T + 1):
        oe *= 1 + g
        v += oe * (1 - b) / (1 + k) ** (s - t)
    oeT = (1 + g) ** T
    tv = oeT * (1 + gT) * (1 - gT / roe) / (k - gT)
    return v + tv / (1 + k) ** (T - t)


def max_entry(r, N, roe, b, k, gT, T, exit_mult=None):
    """达到目标回报 r 的最高买入倍数（价格 / 当前所有者收益）。exit_mult=None 表示退出时按公允价。"""
    g = b * roe
    pv = sum((1 + g) ** t * (1 - b) / (1 + r) ** t for t in range(1, N + 1))
    if exit_mult is None:
        ex = fair_multiple(roe, b, k, gT, T, t=min(N, T)) if N <= T else fair_multiple(roe, b, k, gT, T, T) * (1 + gT) ** (N - T)
    else:
        ex = exit_mult * (1 + g) ** N
    return pv + ex / (1 + r) ** N


def solve(f, target, lo, hi, increasing=True, it=200):
    for _ in range(it):
        m = (lo + hi) / 2
        v = f(m)
        if (v < target) == increasing:
            lo = m
        else:
            hi = m
    return (lo + hi) / 2


def implied_irr(M0, N, roe, b, k, gT, T, exit_mult=None):
    return solve(lambda r: max_entry(r, N, roe, b, k, gT, T, exit_mult), M0, -0.5, 1.0, increasing=False)


def cmd_value(a):
    if a.roe > ROE_CAP:
        print(f"⚠ 增量 Cash ROE {a.roe:.0%} 超过 25% 现实上限，结果按 {a.roe:.0%} 计算，解读时需说明理由。")
    if a.roe <= a.gT:
        sys.exit("增量 ROE 必须大于长期增长率 gT。")
    M0 = a.price / a.oe
    fair = fair_multiple(a.roe, a.b, a.k, a.gT, a.T)
    g = a.b * a.roe
    print("# 价值信条：内在价值与安全边际\n")
    print(f"- 当前价 {a.price:,.2f}；每股所有者收益 {a.oe:,.2f}；当前倍数 {M0:.1f}×（所有者收益收益率 {1/M0:.2%}）")
    print(f"- 可分配 FCF 收益率（所有者收益 × (1−再投资比例) ÷ 价格）：{(1-a.b)/M0:.2%}")
    print(f"- 假设：增量 ROE {a.roe:.0%}，再投资 {a.b:.0%} → 竞争优势期每股增速 {g:.2%}，持续 {a.T} 年后回落到 {a.gT:.0%}；市场要求回报 {a.k:.1%}")
    mos = f"安全边际 {1 - M0 / fair:.0%}" if M0 < fair else "无安全边际"
    print(f"- 公允倍数 {fair:.1f}× → 公允价 {fair*a.oe:,.2f}；现价相对公允 {M0/fair-1:+.0%}（{mos}）\n")
    print("## 达到目标年化的最高买入价（退出时按公允价）\n")
    print("| 目标年化 | 十年：最高价 | 十年：需打折 | 五年：最高价 | 五年：需打折 |")
    print("|---|---|---|---|---|")
    for r in (0.10, 0.13, 0.16):
        row = []
        for N in (10, 5):
            m = max_entry(r, N, a.roe, a.b, a.k, a.gT, a.T)
            row += [f"{m*a.oe:,.2f}（{m:.1f}×）", f"打 {m/fair*10:.1f} 折" if m < fair else "无需折扣"]
        print(f"| {r:.0%} | " + " | ".join(row) + " |")
    print("\n## 现价买入的隐含年化回报\n")
    print("| 退出情景 | 十年 | 五年 |")
    print("|---|---|---|")
    for lab, ex in (("价值回归到公允", None), ("倍数维持不变", M0), ("倍数压缩到 20×", 20.0)):
        print(f"| {lab} | {implied_irr(M0,10,a.roe,a.b,a.k,a.gT,a.T,ex):.1%} | {implied_irr(M0,5,a.roe,a.b,a.k,a.gT,a.T,ex):.1%} |")
    # 隐含预期
    def fT(T):
        return fair_multiple(a.roe, a.b, a.k, a.gT, T)
    yrs = next((T for T in range(1, 81) if fT(T) >= M0), None)
    k_imp = solve(lambda k: fair_multiple(a.roe, a.b, k, a.gT, a.T), M0, a.gT + 0.001, 0.5, increasing=False)
    print("\n## 现价隐含的市场预期\n")
    print(f"- 按 {a.k:.0%} 要求回报，需要每股 {g:.1%} 的增长持续约 {yrs if yrs else '80+'} 年才配得上现价。")
    print(f"- 若只给 {a.T} 年高增长期，现价隐含的长期要求回报约 {k_imp:.1%}。")
    print("\n公允倍数随高增长年数的变化：" + "；".join(f"{T} 年 {fT(T):.1f}×" for T in (5, 10, 15, 20, 30)))


def cmd_lookback(path):
    d = json.load(open(path, encoding="utf-8"))
    N = d["days"] / 365.25
    cg = lambda x: x ** (1 / N) - 1
    tr = (d["P1"] + d["D"]) / d["P0"]
    R = cg(tr)
    L = math.log(tr)
    div = 1 + d["D"] / d["P1"]

    def lens(F0s, F1s, name):
        if min(F0s) <= 0 or min(F1s) <= 0:
            return f"| {name} | 不适用（存在 ≤0 的年份） | | | | |"
        F0, F1 = sum(F0s) / len(F0s), sum(F1s) / len(F1s)
        g = F1 / F0
        m = (d["P1"] / F1) / (d["P0"] / F0)
        cgp, cmp_, cdp = R * math.log(g) / L, R * math.log(m) / L, R * math.log(div) / L
        warn = " ⚠不稳健" if F0 / d["P0"] < 0.02 else ""
        return (f"| {name}{warn} | {cgp*100:+.1f} | {cdp*100:+.1f} | {cmp_*100:+.1f} | "
                f"{d['P0']/F0:.1f}× → {d['P1']/F1:.1f}× | {F0/d['P0']:.1%} → {F1/d['P1']:.1%} |")

    print("# 十年回看：回报从哪里来\n")
    print(f"- 年化回报（主口径，分红不再投资）：**{R:.1%}**（总倍数 {tr:.2f}×，N = {N:.2f} 年）")
    print("\n| 口径 | 生意增长 pp | 分红 pp | 估值 pp | 倍数 买→卖 | 收益率 买→卖 |")
    print("|---|---|---|---|---|---|")
    print(lens(d["F0"], d["F1"], "所有者 FCF"))
    if d.get("E0") and d.get("E1"):
        print(lens(d["E0"], d["E1"], "所有者收益"))
    print("\n说明：三项相加 = 年化回报；两口径估值贡献相差 > 3pp 时需解释（资本开支周期、营运资本、预收款）。")


def main():
    p = argparse.ArgumentParser()
    sp = p.add_subparsers(dest="cmd", required=True)
    v = sp.add_parser("value")
    v.add_argument("--oe", type=float, required=True)
    v.add_argument("--price", type=float, required=True)
    v.add_argument("--roe", type=float, required=True)
    v.add_argument("--b", type=float, required=True)
    v.add_argument("--k", type=float, default=0.09)
    v.add_argument("--gT", type=float, default=0.03)
    v.add_argument("--T", type=int, default=10)
    lb = sp.add_parser("lookback")
    lb.add_argument("path")
    a = p.parse_args()
    if a.cmd == "value":
        cmd_value(a)
    else:
        cmd_lookback(a.path)


if __name__ == "__main__":
    main()
```

## 附录 I：脚本 make_pdf.py

用法：`python3 make_pdf.py report.md output.pdf`（需 `pip install reportlab`）

版式 v2（可读性优化）：正文 10.5pt、行距约 1.7 倍、段后留白；表格 9pt、数字列右对齐、加大内边距；标题与下文不分页；中文按字断行；【事实】等依据标注缩小灰显；Markdown 中用两个空格缩进的列表渲染为二级列表；数学减号自动替换为普通减号（中文字体缺字形）。

```python
#!/usr/bin/env python3
"""把 Buffett Lens 的 Markdown 报告排成投行式 PDF。

用法：python3 make_pdf.py report.md output.pdf
依赖：reportlab（pip install reportlab）。中文字体：优先使用系统中的 TrueType CJK 字体，
找不到时用 reportlab 内置的 STSong-Light（无需字体文件）。

报告开头用 --- 包裹的元数据块生成第 1 页仪表盘，字段：
company ticker exchange date price currency label oneliner confidence
thesis / kpis / watch / risks（列表，用 "- " 开头；kpis 写成 "名称: 数值"）
元数据块之后的正文按 Markdown 渲染：# ## ### 标题、段落、- / 1. 列表、| 表格 |、> 引用、代码块（三个反引号围起）、**粗体**、---。
"""
import os, re, sys
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.cidfonts import UnicodeCIDFont
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer, Table,
                                TableStyle, PageBreak, Preformatted, HRFlowable)

NAVY = colors.HexColor("#14284B"); GOLD = colors.HexColor("#B08D3C"); INK = colors.HexColor("#1E2329")
MUTED = colors.HexColor("#5C6470"); LINE = colors.HexColor("#D5D9DE"); BAND = colors.HexColor("#F3F4F6")


def register_fonts():
    cands = ["/usr/share/fonts/truetype/wqy/wqy-zenhei.ttc", "/usr/share/fonts/truetype/wqy/wqy-microhei.ttc",
             "/usr/share/fonts/truetype/droid/DroidSansFallbackFull.ttf", "/System/Library/Fonts/STHeiti Medium.ttc",
             "/Library/Fonts/Arial Unicode.ttf", "C:/Windows/Fonts/msyh.ttc", "C:/Windows/Fonts/simhei.ttf"]
    for p in cands:
        if os.path.exists(p):
            try:
                kw = {"subfontIndex": 0} if p.endswith(".ttc") else {}
                pdfmetrics.registerFont(TTFont("CJK", p, **kw))
                return "CJK"
            except Exception:
                pass
    pdfmetrics.registerFont(UnicodeCIDFont("STSong-Light"))
    return "STSong-Light"


F = register_fonts()
# 版式参数（v2：提高可读性）：正文 10.5pt、行距约 1.7 倍、段后 7pt；表格 9pt；标题与下文保持同页
BODY, LEAD = 10.5, 18
S = {
    "body": ParagraphStyle("body", fontName=F, fontSize=BODY, leading=LEAD, textColor=INK, spaceAfter=7),
    "small": ParagraphStyle("small", fontName=F, fontSize=8.5, leading=12, textColor=MUTED),
    "cell": ParagraphStyle("cell", fontName=F, fontSize=9, leading=13.5, textColor=INK),
    "celln": ParagraphStyle("celln", fontName=F, fontSize=9, leading=13.5, textColor=INK, alignment=2),
    "cellh": ParagraphStyle("cellh", fontName=F, fontSize=9, leading=13.5, textColor=colors.white),
    "h1": ParagraphStyle("h1", fontName=F, fontSize=19, leading=26, textColor=NAVY, spaceBefore=2, spaceAfter=4, keepWithNext=1),
    "h2": ParagraphStyle("h2", fontName=F, fontSize=14, leading=20, textColor=NAVY, spaceBefore=16, spaceAfter=4, keepWithNext=1),
    "h3": ParagraphStyle("h3", fontName=F, fontSize=11.5, leading=17, textColor=GOLD, spaceBefore=12, spaceAfter=4, keepWithNext=1),
    "quote": ParagraphStyle("quote", fontName=F, fontSize=BODY, leading=LEAD, textColor=NAVY, leftIndent=12, rightIndent=6,
                            borderPadding=(7, 8, 7, 8), backColor=BAND, spaceBefore=6, spaceAfter=10),
    "bullet": ParagraphStyle("bullet", fontName=F, fontSize=BODY, leading=LEAD - 0.5, textColor=INK, leftIndent=16,
                             bulletIndent=4, spaceAfter=4),
    "bullet2": ParagraphStyle("bullet2", fontName=F, fontSize=BODY - 0.5, leading=LEAD - 1.5, textColor=INK, leftIndent=30,
                              bulletIndent=18, spaceAfter=3),
    "code": ParagraphStyle("code", fontName=F, fontSize=8.5, leading=12.5, textColor=INK, backColor=BAND, leftIndent=6,
                           borderPadding=6, spaceBefore=4, spaceAfter=8),
    "dash_t": ParagraphStyle("dash_t", fontName=F, fontSize=11, leading=15, textColor=NAVY, spaceAfter=3),
    "dash_b": ParagraphStyle("dash_b", fontName=F, fontSize=9.8, leading=15, textColor=INK),
}
for _v in S.values():
    _v.wordWrap = "CJK"  # 中文按字断行，避免在数字前后的空格处提前换行
S["cellhn"] = ParagraphStyle("cellhn", parent=S["cellh"], alignment=2)
NUM = re.compile(r"^[\s+\-−~≈约]*[\d.,]+[\s%×xX倍亿万元美元pp]*([→~\-/（(].*)?$")


def inline(t):
    t = t.replace("−", "-")  # 部分中文字体缺少数学减号字形
    t = t.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    t = re.sub(r"\*\*(.+?)\*\*", r'<font color="#14284B">\1</font>' if F == "STSong-Light" else r'<font color="#14284B"><b>\1</b></font>', t)
    t = re.sub(r"`(.+?)`", r'<font color="#5C6470">\1</font>', t)
    t = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r'<link href="\2" color="#14284B">\1</link>', t)
    # 依据强度标注（【事实】【推断】……）缩小、灰显，减少对正文阅读的干扰
    t = re.sub(r"(【[^】]{1,40}】)", r'<font size="8" color="#8A919B">\1</font>', t)
    return t


def parse_meta(text):
    meta, body = {}, text
    m = re.match(r"^---\s*\n(.*?)\n---\s*\n", text, re.S)
    if m:
        body = text[m.end():]
        key = None
        for line in m.group(1).splitlines():
            if re.match(r"^\s*-\s+", line) and key:
                meta.setdefault(key, [])
                if isinstance(meta[key], list):
                    meta[key].append(re.sub(r"^\s*-\s+", "", line).strip())
            elif ":" in line:
                key, v = line.split(":", 1)
                key, v = key.strip(), v.strip()
                meta[key] = v if v else []
    return meta, body


def table_flow(rows, width):
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    lens = [max(len(re.sub(r"\*\*", "", r[i])) for r in rows) + 2 for i in range(ncol)]
    tot = sum(lens)
    cw = [max(width * l / tot, 14 * mm) for l in lens]
    k = width / sum(cw); cw = [c * k for c in cw]
    isnum = lambda c: bool(NUM.match(c.replace("**", "").strip()))
    numcol = [j > 0 and sum(isnum(r[j]) for r in rows[1:] if r[j].strip()) >= max(1, 0.6 * sum(1 for r in rows[1:] if r[j].strip()))
              for j in range(ncol)]

    def sty(i, j, c):
        if i == 0:
            return S["cellhn"] if numcol[j] else S["cellh"]
        return S["celln"] if numcol[j] and isnum(c) else S["cell"]
    data = [[Paragraph(inline(c), sty(i, j, c)) for j, c in enumerate(r)] for i, r in enumerate(rows)]
    t = Table(data, colWidths=cw, repeatRows=1)
    st = [("BACKGROUND", (0, 0), (-1, 0), NAVY), ("VALIGN", (0, 0), (-1, -1), "TOP"),
          ("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE), ("TOPPADDING", (0, 0), (-1, -1), 5),
          ("BOTTOMPADDING", (0, 0), (-1, -1), 5), ("LEFTPADDING", (0, 0), (-1, -1), 6), ("RIGHTPADDING", (0, 0), (-1, -1), 6),
          ("LINEBELOW", (0, -1), (-1, -1), 0.8, NAVY)]
    for i in range(1, len(rows)):
        if i % 2 == 0:
            st.append(("BACKGROUND", (0, i), (-1, i), BAND))
    t.setStyle(TableStyle(st))
    return t


def md_flow(body, width):
    out, lines, i = [], body.splitlines(), 0
    para = []

    def flush():
        if para:
            out.append(Paragraph(inline(" ".join(para)), S["body"])); para.clear()
    while i < len(lines):
        ln = lines[i]
        s = ln.strip()
        if s.startswith("`" * 3):
            flush(); j = i + 1; buf = []
            while j < len(lines) and not lines[j].strip().startswith("`" * 3):
                buf.append(lines[j]); j += 1
            out.append(Preformatted("\n".join(buf).replace("−", "-"), S["code"])); i = j + 1; continue
        if s.startswith("|"):
            flush(); rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", c) for c in cells if c):
                    rows.append(cells)
                i += 1
            out.append(Spacer(1, 4)); out.append(table_flow(rows, width)); out.append(Spacer(1, 12)); continue
        if re.match(r"^#{1,3}\s", s):
            flush(); lvl = len(s) - len(s.lstrip("#")); txt = s[lvl:].strip()
            if lvl == 1 and out:
                out.append(PageBreak())
            out.append(Paragraph(inline(txt), S[f"h{lvl}"]))
            if lvl == 1:
                out.append(HRFlowable(width="100%", thickness=1.2, color=GOLD, spaceBefore=2, spaceAfter=12))
            elif lvl == 2:
                out.append(HRFlowable(width="100%", thickness=0.5, color=LINE, spaceBefore=1, spaceAfter=8))
        elif re.match(r"^(-|\*|\d+\.)\s", s):
            flush(); b = re.match(r"^(-|\*|\d+\.)\s", s).group(1)
            nested = len(ln) - len(ln.lstrip()) >= 2
            out.append(Paragraph(inline(s[len(b) + 1:]), S["bullet2" if nested else "bullet"],
                                 bulletText=("–" if nested else "•") if b in "-*" else b))
        elif s.startswith(">"):
            flush(); out.append(Paragraph(inline(s.lstrip("> ")), S["quote"]))
        elif s in ("---", "***"):
            flush(); out.append(HRFlowable(width="100%", thickness=0.4, color=LINE, spaceBefore=4, spaceAfter=4))
        elif not s:
            flush()
            if out and isinstance(out[-1], Paragraph) and out[-1].style.name in ("bullet", "bullet2"):
                out.append(Spacer(1, 5))
        else:
            para.append(s)
        i += 1
    flush()
    return out


def dashboard(meta, width):
    g = lambda k, d="": meta.get(k, d) if not isinstance(meta.get(k), list) else d
    L = lambda k: meta.get(k) if isinstance(meta.get(k), list) else []
    f = []
    head = Table([[Paragraph(f'<font size="18" color="white">{inline(g("company"))}</font>', S["body"]),
                   Paragraph(f'<font color="white">{inline(g("ticker"))}  |  {inline(g("exchange"))}<br/>{inline(g("date"))}'
                             + (f'<br/>{inline(g("price"))} {inline(g("currency"))}' if g("price") else "") + "</font>", S["small"])]],
                 colWidths=[width * 0.68, width * 0.32], rowHeights=[26 * mm])
    head.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), NAVY), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                              ("LEFTPADDING", (0, 0), (-1, -1), 10), ("ALIGN", (1, 0), (1, 0), "RIGHT")]))
    f += [head, Spacer(1, 4),
          Paragraph('<font color="#B08D3C">COMPANY ANALYSIS IN BUFFETT LENS  |  四大信条企业分析</font>', S["small"]), Spacer(1, 6)]
    left = [Paragraph("结论", S["dash_t"]),
            Paragraph(f'<font size="13" color="#B08D3C">{inline(g("label"))}</font>', S["dash_b"]), Spacer(1, 4),
            Paragraph(inline(g("oneliner")), S["dash_b"]), Spacer(1, 6), Paragraph("投资逻辑", S["dash_t"])]
    left += [Paragraph(inline(x), S["bullet"], bulletText="•") for x in L("thesis")]
    kp = [[Paragraph(inline(k.split(":", 1)[0]), S["cell"]), Paragraph(inline(k.split(":", 1)[1] if ":" in k else ""), S["cell"])]
          for k in L("kpis")] or [[Paragraph("—", S["cell"]), Paragraph("", S["cell"])]]
    kt = Table(kp, colWidths=[width * 0.22, width * 0.2])
    kt.setStyle(TableStyle([("LINEBELOW", (0, 0), (-1, -1), 0.4, LINE), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                            ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3)]))
    right = [Paragraph("关键指标", S["dash_t"]), Spacer(1, 2), kt]
    body = Table([[left, right]], colWidths=[width * 0.56, width * 0.44])
    body.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    f += [body, Spacer(1, 10)]
    strip = [[Paragraph("跟踪变量", S["dash_t"]), Paragraph("主要风险", S["dash_t"])],
             [[Paragraph(inline(x), S["bullet"], bulletText="•") for x in L("watch")] or "",
              [Paragraph(inline(x), S["bullet"], bulletText="•") for x in L("risks")] or ""]]
    st = Table(strip, colWidths=[width / 2, width / 2])
    st.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), BAND), ("VALIGN", (0, 0), (-1, -1), "TOP"),
                            ("TOPPADDING", (0, 0), (-1, -1), 5), ("LEFTPADDING", (0, 0), (-1, -1), 8)]))
    f += [st, Spacer(1, 6), Paragraph(f'信心程度：{inline(g("confidence"))}', S["small"])]
    return f


def build(md_path, pdf_path):
    meta, body = parse_meta(open(md_path, encoding="utf-8").read())
    W, H = A4; m = 19 * mm; width = W - 2 * m
    title = f'{meta.get("company", "")} {meta.get("ticker", "")}'.strip()

    def deco(c, doc):
        c.saveState(); c.setFont(F, 7.5); c.setFillColor(MUTED)
        c.drawString(m, H - 10 * mm, f"{title}  |  Company Analysis in Buffett Lens")
        c.drawRightString(W - m, H - 10 * mm, str(meta.get("date", "")))
        c.setStrokeColor(GOLD); c.setLineWidth(0.6); c.line(m, H - 11.5 * mm, W - m, H - 11.5 * mm)
        c.drawString(m, 9 * mm, "AI 辅助生成，基于公开资料，不构成投资建议。")
        c.drawRightString(W - m, 9 * mm, f"{doc.page}")
        c.restoreState()

    doc = BaseDocTemplate(pdf_path, pagesize=A4, leftMargin=m, rightMargin=m, topMargin=18 * mm, bottomMargin=17 * mm,
                          title=title, author="Company Analysis in Buffett Lens")
    fr = Frame(m, 16 * mm, width, H - 34 * mm, id="f")
    doc.addPageTemplates([PageTemplate(id="p", frames=[fr], onPage=deco)])
    story = []
    if meta:
        story += dashboard(meta, width) + [PageBreak()]
    story += md_flow(body, width)
    if story and isinstance(story[0], PageBreak):
        story = story[1:]
    doc.build(story)
    print(f"PDF 已生成：{pdf_path}（字体 {F}）")


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    build(sys.argv[1], sys.argv[2])
```

## 附录 J：巴菲特人物视角（来自 warren-buffett-perspective）

来源：A99 用"女娲"方法蒸馏的 `warren-buffett-perspective` 技能。依据是 1965–2025 年的伯克希尔股东信、1994–2025 年的股东大会记录、Alice Schroeder 的授权传记《滚雪球》、芒格的第三方视角，以及 CNBC 长期访谈。原文和 6 份调研底稿（著作、对话、表达 DNA、外部评价、关键决策、时间线）放在技能包的 `references/buffett-perspective/` 下，公开版见 GitHub `No5fisher/ai-skills`。

**本技能怎么用它**：
- 四大信条负责"用数字回答"，本附录负责"用巴菲特的判断方式复核"。
- 用在两处：第 7 步的启发式快检，以及报告第七章"致股东的一页信"。
- 不整篇角色扮演。除一页信以外，全文都用分析师口吻。

### J1 企业研究四问（与四大信条的对应）

| 巴菲特四问 | 核心问题 | 对应信条 |
|---|---|---|
| 能力圈 | 能否用一段话向外祖母解释清楚它怎么赚钱？10 年后这个行业还会是今天的样子吗？ | B1、B2 |
| 护城河 | 如果一个有钱、有人的对手（如亚马逊）今天全力进入，五年后它的利润率还守得住吗？ | B3、F3 |
| 管理层 | 历史上的收购、分红、回购是否诚实理性？说过的话和做过的事是否一致？是在经营自家生意，还是在管别人的钱？ | M1–M3、F4 |
| 价格 | 以合理价格买优秀企业，而不是以便宜价格买平庸企业；所有者收益 = 净利润 + 折旧摊销 − 维持竞争力所需的资本开支 | F2、V1、V2 |

### J2 五个心智模型（含局限）

| 模型 | 一句话 | 本技能的用法 | 局限（必须一并考虑） |
|---|---|---|---|
| 市场先生 | 市场是仆人，不是老师；它每天报价，你可以利用它的情绪 | 股价大跌时问"内在价值今天变了吗"；只有内在价值下降才需要行动 | 前提是自己的价值判断对；判断错了，"无视市场"就成了固执（纺织厂、Dexter Shoe） |
| 护城河 | 没有结构性优势，利润终将被竞争侵蚀到平均水平 | 品牌溢价、转换成本、网络效应、成本优势、监管壁垒，逐项举证 | 技术颠覆会悄悄侵蚀（柯达、报纸）；Kraft Heinz 低估了自有品牌对大众品牌的侵蚀 |
| 能力圈 | 知道边界比扩大边界更重要 | B1 判断与结论信心降级的依据 | 错过亚马逊、谷歌、微软、Meta 的代价以数千亿美元计；"看不懂"有时是借口，背后是估值框架天然厌恶成长 |
| 内在价值 + 安全边际 | 价格是你付出的，价值是你得到的 | 两阶段所有者收益模型；安全边际最好在 30% 以上 | 内在价值是"有根据的猜测"；对高增长公司系统性保守 |
| 时间与复利 | 时间是好公司的朋友、平庸公司的敌人 | 问"我能想象十年后还持有它吗" | "永远持有"有时是不肯认错的伪装；纺织厂拖了 20 年才关 |

价值观的演进：1.0 版是格雷厄姆式的"烟蒂股"；2.0 版是芒格之后的"以合理价格买优秀企业"（喜诗糖果、可口可乐、GEICO）；3.0 版是苹果之后，把消费品框架扩展到科技消费品。判断时注明公司适用哪个版本。

### J3 八条决策启发式（第 7 步快检用）

1. **市场关闭十年测试**：如果市场关闭十年、看不到报价，你还会买吗？
2. **自有资金测试**：你愿意把自己的钱全部放进去十年吗？
3. **别人贪婪时恐惧，别人恐惧时贪婪**：市场情绪是反向指标，不是行动指南。
4. **好骑手需要好马**：管理层救不了糟糕的商业模式；先看生意，再看人。
5. **主动记录并公开错误**：管理层是否像股东信那样坦白"我们犯了什么错"？（对应 M2）
6. **永远不借钱下注**：如果判断错了 20%，还撑得住吗？（对应 A5 负债性质、举债回购）
7. **不买不理解的东西**：流行、别人赚钱、怕错过，都不是理由。
8. **价格是市场给的，价值是你算出来的**：波动不是风险，永久性的资本损失才是。

**快检方法**：挑出与该公司最相关的 3–4 条，每条用一句话回答"通过 / 存疑 / 不通过"，并附理由。如果快检结论与十二原则评分卡冲突（例如评分卡显示"价格合适"，但"市场关闭十年测试"通不过），必须在摘要中说明冲突，并以更保守的一方为准。

### J4 表达 DNA（只用于"致股东的一页信"）

- **结构**：先讲故事，结论放后面。用"具体故事或自嘲 → 一个令人意外的承认 → 浮现出普适原则"的顺序，把原则藏在故事里，不直接宣讲。
- **语言**：中西部式的朴素口语，外祖母也听得懂；比喻取材于棒球、农场、桥牌和奥马哈的日常生活。
- **用词**：护城河、所有者收益、能力圈、市场先生、安全边际、内在价值、优秀的生意。**绝不使用** EBITDA、阿尔法、贝塔、夏普比率这类术语。
- **确定性**：对生意质量说得直接；对市场时机永远谦逊；对自己的错误主动提起。
- **数字**：精确地嵌入故事里，只能用正文已经算出的数字，不能新增。

### J5 诚实边界（引用本附录时必须遵守）

- 人物视角是根据公开著作和行为推断的，不是本人观点，也无法捕捉他内心真实的不确定性。
- 他的一些言行之间存在矛盾，不要调和，并列呈现即可：
  - "最喜欢的持有期是永远"，但 2024 年减持了约一半苹果；
  - "不预测市场"，但 2008 年发表了《买入美国》；
  - 公开嘲讽衍生品，同时签过大额看跌期权。
- 2026 年以后，巴菲特对 AI、地缘政治等新议题的判断没有一手来源，不要替他做出具体判断。

## 附录 K：跨平台使用（Claude / ChatGPT / 其他 AI）

本技能只用纯文本、Python 标准库和 reportlab，不依赖任何平台的专有工具名。不同 AI 平台的能力不同，按下面的规则降级处理：

| 所需能力 | 有 | 没有时的做法 |
|---|---|---|
| 联网搜索 / 网页读取 | 按附录 C 取数 | 请用户上传年报、10-K、20-F 或财报截图；仍然取不到的标注【缺失】，绝不凭记忆补数字 |
| 代码执行（Python） | 运行附录 G、H、I 的脚本 | 按附录 D、E 的公式手算，列出每一步的中间结果，并标注【手算】；估值部分至少给出基准情景和一个保守情景 |
| 生成或下载文件 | 生成 PDF 交付 | 只输出 Markdown 全文，提示用户在本地运行 `python3 make_pdf.py report.md out.pdf` |
| 长上下文 | 一次读完全部附录 | 先读正文和附录 D、E、J，其余附录按需检索 |

**平台安装方式**（详见仓库中的 README）：
- **Claude**（claude.ai、Claude Code、Claude Desktop）：把整个文件夹上传或复制到 skills 目录。
- **ChatGPT（按 Skill 安装，首选）**：ChatGPT 的 Skills 采用同一套 Agent Skills（SKILL.md）开放规范。在 ChatGPT 的 Skills 页面（侧栏"Plugins"中的 Skills 标签，界面名称以当前版本为准）上传 `company-analysis-in-buffett-lens.zip`，安装后可以自动触发，也可以在对话里用 @ 点名调用。
- **Codex 及其他支持 Agent Skills 规范的工具**：把整个文件夹复制到该工具的 skills 目录（Codex 为 `.agents/skills/`）。
- **ChatGPT 账号暂未开放 Skills 时（备用）**：建一个自定义 GPT，把 `adapters/chatgpt-gpt-instructions.md` 粘贴到 Instructions，再把 `dist/SKILL-all-in-one.md` 和三个脚本上传为 Knowledge。
- **Gemini Gems、DeepSeek、Kimi、豆包等不支持 Skills 的平台**：把 `adapters/generic-system-prompt.md` 粘贴为系统提示或第一条消息，再上传 `dist/SKILL-all-in-one.md`。