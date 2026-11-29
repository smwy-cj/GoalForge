# 自检记录 — DOC025 run02 attempt-01

> **这是生成方自检（同一生成会话内完成），不是独立语义评审，也不是形式证明。** 独立语义审查、形式证明、人工接受均未执行，状态见第 5 节。

## 1. 生成方自检

### 1.1 候选是否被压薄

- 27 轮 → 25 条原始候选（C001–C025），全部窗口（13 个）逐一处理，`passes[0].window_results` 13 条全为 processed。
- 未按“主要需求”先做摘要：T003 的“either … or … or …”三选一先整条捕获（C004），再按独立结果拆到 G004/G011/G016；T005 的搜索→选职位→Easy Apply→提交先整条捕获（C005/C006/C007）再整理；T011 的两个问题（已认识的人 / 群组）分别保留 C010–C012。
- 无候选的窗口：W0004 含 T007 的动态内容（有 C008/C009），实际只有 W0013（T024–T026，纯结束语与致谢）没有候选；该窗口仍记录为 processed。

### 1.2 复合目标拆分与合并

- 拆分 3 条：C002（人脉+行业动态 → G011/G016）、C004（三选一 → G011/G016/G004）、C012（群组帖子+群内连接 → G016/G014）。
- 合并 5 条：C003→G004、C007→G003、C014→G005、C016→G006、C023→G018。合并理由均为“同一动作/同一结果的不同侧面”，手段与目的未强行分离，也未把“简历上传”与“Easy Apply”合并。
- 排除 2 条：C018（界面分类清单，无目的）、C025（使用时段与频率习惯）。理由写在 `extraction-ledger.json.entries`，没有以“出现少”为理由删项。
- 未拆的复合：C005 的关键词/地点/筛选是同一搜索动作的多个限定（AND 保留）；C006 的 Easy Apply 与提交属同一申请动作，未机械拆分。

### 1.3 条件 / 否定 / 强度 / 方式

- 强度：`usually want to`（G004/G011）、`sometimes`（G017）、`often wish`（G018）、`looks active and relevant`（G013）、`once I'm a member`（G014）、`already know`（G012）均原样保留，未升级为 must。
- 让步：G001 保留 “the market is not that good now? But I still …”。
- 选定方式：G003 保留 Easy Apply + 复用 LinkedIn 资料；G005 保留“应用或邮件，按设置”的二选一，未被固定为单一渠道。
- 条件未扩散：G002 的筛选维度（date posted / experience levels）未被写成通用筛选能力；G013 的“基于 profile 与 connections”只绑定该目标。

### 1.4 精化组：判断已执行，但无成立组

逐组判断结果（全部写入 `kaos-decisions.json.groups`，均含 normal + exception 两类场景检查）：

| 组 | 父 → 子 | 结果 | 判断 |
|---|---|---|---|
| GR1 | G001 → G002/G004/G005 | proposed / partial | 仅覆盖 LinkedIn 内三条职位发现通道；父目标含 “various job boards”，异常场景为反例，充分性不成立 |
| GR2 | G011 → G012/G014 | proposed / partial | 缺少网络外陌生人路径（G015 未解决），异常场景为反例，充分性不成立 |

**已检查但未建组的目标集合（不建的理由）**：

- G016（首页动态）：G017（点赞/评论）不构成“共同满足”，G013 仅通过 R6 提供内容来源，属帮助而非充分 → 不建。
- G005（职位提醒）：G006 只是配置动作，配置不足以产生推荐内容 → 不建。
- G003（提交申请）、G007（已保存职位）、G008（资料编辑）：无子目标可展开，原文亦无“整组满足”的表述 → 不建。
- G009/G010 与 G008 同属资料维护但为并列动作，非父子 → 不建。
- 未为 G001 之外的任何目标硬造根目标；模型保持多根（G001/G003/G007/G008/G009/G010/G011/G015/G016/G018 等）。

### 1.5 联系：已建 8 条，另记录“已检查但依据不足”

已建（全部 supported，均有实际关系原句）：R1 具体化（G002→G001）、R2/R3/R4/R5/R6/R7 贡献、R8 过程先后（G002→G003）。

**已检查但未建的联系**：

- G009→G003（上传简历 → Easy Apply 复用资料）：原文未说明简历供 Easy Apply 使用，属推测 → 不建。
- G008→G013（维护资料 → 群组建议更准）：原文只说建议“based on my profile and connections”，未说维护资料会改善建议 → 依据不足，不建。
- G010→G001（open to work → 被发现机会）：原文未提招聘方发现，属外部推测 → 不建。
- G017→G011（互动 → 人脉）：原文未把点赞评论与人脉增长关联 → 不建。
- G015→G011：本可作为贡献记录，但 G015 本身为推断目标且方式未知，避免用弱端点造边 → 仅通过 GR2 的异常场景记录该影响。
- 仅同主题（G009/G010 与 G008；G004 与 G002 同属“看职位”）不构成联系。

### 1.6 是否有为凑层级造根

无。未新建原文没有的上层目标；G001 是原文 “explore the opportunities on various job boards” 的直接表述，不是为了连边补的根。

## 2. 工程检查实际结果（复制自 attempt-summary.json）

```json
"coverage_check": {"exit_code": 0, "structure": "passed", "workflow": "recorded", "pending": [],
  "counts": {"source_segments": 27, "windows": 13, "raw_candidates": 25, "final_goals": 18,
             "source_checks": 9, "actual_passes": 1,
             "dispositions": {"keep": 15, "split": 3, "merge": 5, "exclude": 2}}}
"tracing_status": "completed"
"declared_vs_effective_downgraded": []
"inspection": {"structure": "passed", "readiness": "reviewable",
               "independent_semantic": "not_run", "formal_proof": "not_run", "human": "pending"}
"counts": {"goals": 18, "relations": 8, "groups": 2, "established_groups": 0,
           "raw_candidates": 25,
           "support_labels": {"direct": 17, "inferred": 1, "insufficient": 0, "contradicted": 0},
           "issues": 8, "blocking_issues": 0}
"warnings": []
```

- 交付文件：`delivery/goal-model.html`、`goal-model.json`、`goal-model.md`、`goal-model.svg`、`goal-relations.svg`、`manifest.json`、`attachments/`（extraction、judgments、kaos-decisions、source.txt、inspection）。
- 8 条 issues 全部 non-blocking：5 条来自 review_questions / decisions.questions，2 条为 proposed 组的“尚未成立”提示，1 条为模型级问题。

## 3. 未决问题清单

| 对象 | 问题 | 状态 |
|---|---|---|
| G015 | 原文只说请求被忽略/受限，未说可接受方式（额度、其他渠道等）；目标按受阻目的推断保留 | 未解决（原文无更多信息） |
| GR1 | 只覆盖 LinkedIn 内通道，未覆盖 “various job boards”；应补渠道目标还是收窄 G001 范围 | 未解决 |
| GR2 | 缺网络外陌生人路径且依赖 G015，是否应保持候选 | 未解决 |
| R7 | G006（频率/通知类型配置）算帮助关系还是同一目标的设置细节 | 未解决（保留 supported + 问题） |
| G008/G009/G010 | 上传简历、open to work 仅为第二人称功能描述，目标资格存疑 | 未解决（已保留为动作目标，未升级强度） |
| 模型级 | 本访谈以操作步骤叙述为主，操作型目标是否整体视为目标 | 未解决 |

## 4. 实际执行情况（自报）

- 原文阅读：源文 27 轮完整读 1 遍（全文打印逐轮阅读），全篇校正时按窗口回查第 2 遍（T003–T023 的关键句逐一比对）。
- 补查：无独立追加 pass；全篇校正阶段发现 T007 的动态来源需与 T011 群组、T013 提醒串联，已在同一 pass 内跨窗引用（未伪称首轮发现新候选）。
- 修复次数：1 次（judgment_template 的 inference 引用错误），见 `repair-log.md`；第 2 次运行成功。
- 耗时（自报）：约 40 分钟（含技能阅读、13 窗口编制、spec 编制、两次 harness）。
- 停止原因：全部窗口处理完成、候选处置与联系/组判断均已编制；剩余缺口（G015 方式、GR1/GR2 完整性、功能描述的目标资格）原文无法解决，按“无新证据即停止该问题循环”保留为问题。
- 未做的事：未读仓库其他目录、未读同文档其他 run 目录、未联网检索论文或参考答案。

## 5. 明确未执行的阶段

- 独立语义审查：**not_run**（本文件是生成方自检，同一会话内完成，不构成独立性）
- 形式证明：**not_run**（精化充分性、可实现性未证明；程序只校验引用与无环）
- 人工接受：**pending**（`review.status=pending`，未从任何分项意见推断认可）
- 覆盖完整性：`structure=passed / workflow=recorded` 仅表示记录可核对、去向已登记，**语义完整性未评定**（工具恒报 semantic_completeness=not_assessed）。
