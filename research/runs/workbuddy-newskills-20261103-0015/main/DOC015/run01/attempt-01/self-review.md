# 自检记录（生成方自检）

> 本文件是**生成方自检**，由同一生成会话撰写，**不是独立语义评审**。独立语义审查、形式证明与人工接受均未执行（见第 5 节）。

## 1. 生成方自检

### 1.1 候选是否被压薄

- 原文 60 轮，按 4/步长 2 生成 29 个窗口；逐窗捕获 62 条原始候选（`keep 36 / merge 20 / split 1 / exclude 5`），未先压成“主要需求”。
- W0001、W0007、W0028、W0029 为寒暄或收尾，无达成的意图，如实记为 `processed` 且无候选；其余窗口均有候选或已由跨窗证据承接。
- 全部候选均有 `pass_id=P1` 与精确唯一引文；生成脚本对 62 条候选、39 个目标、23 条关系、2 个组的每条 `quote` 断言为对应轮次的唯一子串，harness 无 `ambiguous` 警告。

### 1.2 复合目标拆分

- T011 拆为 G001（定义最低系统需求、含协作获取输入）与 G002（后端效率支持个性化）。
- T017 拆为 G003–G006 四个优先目标；排名句 C012 作为四项的 context，不另立目标。
- T019/T031/T033 的推荐手段分别落到 G007、G008、G009、G010；T023/T025 的质量手段落到 G012–G018；T027/T041 的广告与透明性落到 G019–G022；T037 的社区功能落到 G026–G029；T047 的 UX 落到 G035/G036。
- 合并而非拆分的例子：C006 并入 G001（同一需求定义动作的协作方式）；C033/C032 并入 G007（同一历史/偏好个性化）；C037/C043/C044/C058 并入 G009（同一新鲜多样化结果）；C045 并入 G021（位置平衡的具体做法）；C061/C062 并入 G003（优先级与并列约束）。

### 1.3 条件、否定、强度

- 保留的强度/频率词：`at the bare minimum`（G001）、`of utmost importance`（G004）、`main goal`（G003）、`usually`（G021）、`sometimes`（G025）、`try`（G023/G030/G032）、`for new users`（G023/G024）、`for each and every podcast`（G012）、`recently started`（G028/G031）。
- 保留的否定/避免意图：广告不 distract/detract（G021）、不牺牲功能（G033）、不偏离既有兴趣太远（G037）、不因巨量数据处理破坏体验（G033）。
- 未把现状自动升级为要求：C054（既有发布节奏 + sleep timer 示例）排除；C001（“像终端用户一样”的工作原则）排除；C002–C004（角色概述）排除；理由均在 `extraction-ledger.json` 的 entries 中。

### 1.4 精化组反例

- GR1（G017 ← G013、G014）：normal 与 exception 两类检查均为 `supports`；两项子目标均 direct，依赖关系 R13/R14 均 supported，故 `supported + complete`。异常场景专测“只有一项达标”，AND 结构缺一不可。
- GR2（G004 ← G011、G031、G012）：normal `supports`，exception（聋盲用户）`unknown`，故如实保持 `proposed + partial`，未绘成成立层级；缺口写入 questions。
- G003 推荐组与 G005 社区组经检查无法声称“共同满足”，未建组；该判断以 model 级 question 记录，未用贡献/先后边冒充精化。

### 1.5 是否为凑层级造根

- 未造根。T009 的角色概述（“通过功能提升用户与创作者体验”）作为概括句排除，避免生成无独立验收内容的泛化根目标；模型为多根图，39 个目标均保留各自主体与结果。
- 未为连边新增节点；所有关系端点均为已有目标。

### 1.6 关系与“已检查但无依据”

- 23 条关系全部有实际关系原句：15 条 `supported`、8 条 `proposed`；无 `rejected`（未评估过的对不补写 rejected）。
- `specialization` 与 `precedes` 两类经全文检查无可引用原句，未建边：原文没有“特定情境目标→一般目标”的明确表述，也没有以先后结果为目的的句子。
- 逐对检查但未建立联系的记录已写入 `kaos-decisions.json` 的 model 级 question：G032↔G034、G030↔G009、G039↔G020/G003、G022↔G019、G035↔G038、G036↔G003、G006↔G030，各自写明“原文无可引用依据/对象不同/末句概括无法绑定单项”的理由。

## 2. 工程检查实际结果

```json
"coverage_check": {
  "exit_code": 0,
  "structure": "passed",
  "workflow": "recorded",
  "pending": [],
  "counts": {
    "source_segments": 60,
    "windows": 29,
    "raw_candidates": 62,
    "final_goals": 39,
    "source_checks": 20,
    "actual_passes": 1,
    "dispositions": {"exclude": 5, "keep": 36, "merge": 20, "split": 1}
  }
},
"inspection": {
  "structure": "passed",
  "readiness": "reviewable",
  "independent_semantic": "not_run",
  "formal_proof": "not_run",
  "human": "pending"
},
"counts": {
  "goals": 39,
  "relations": 23,
  "groups": 2,
  "established_groups": 1,
  "raw_candidates": 62,
  "support_labels": {"direct": 39, "inferred": 0, "insufficient": 0, "contradicted": 0},
  "issues": 15,
  "blocking_issues": 0
},
"declared_vs_effective_downgraded": [],
"warnings": []
```

- `coverage_check` 退出码 0，`pending` 为空；`workflow=recorded` 仅表示去向与声明范围已记录，`semantic_completeness=not_assessed`。
- 39 项目标支持全部为 `direct`，无 `downgraded`；无 blocking issue。
- 15 条 issue 均为非阻断：8 条 proposed 关系提示、3 条 group 提示（GR2 的范围问题 + GR1 的范围问题 + GR2 待确认组）、2 条 goal 提示（同一条 review_question 落在 G009/G037）、2 条 model 提示（未建组说明 + 已检查但无依据清单）。

## 3. 未决问题清单

1. **G009 ↔ G037 的张力**：G009 要求提供超出用户明确请求的新内容，G037 要求推荐不要偏离既有兴趣太远；原文未给边界或优先级（review_question，已进入 G009/G037 的 issue）。
2. **GR2 无障碍范围**：原文只点名多语言、语音/键盘、字幕；聋盲或认知障碍用户未见覆盖，父目标是否应限定为这三项？（group question）
3. **GR1 质量标准范围**：T023 把字幕与创作者优化建议也称为确保高质量标准的手段，GR1 只用违禁内容筛查 + 音质/制作两项；范围是否应扩大？（group question）
4. **推荐/社区未建组**：两处均有多个手段目标，但原文不足以声称“共同满足即实现父目标”；是否需要补充验收标准或进一步拆分？（model question）
5. **已检查但无依据的配对**：见 1.6 与 `kaos-decisions.json` 的 model 级记录。
6. blocking issue：无。

## 4. 实际执行情况

- 完整读原文 1 遍（60 轮、29 窗）；写作时按引文逐条回查原文并做唯一性断言；全篇校正 1 轮，未追加定向补查。
- harness 运行 2 次，均一次成功，**0 次 repair**。第 2 次仅补充“已检查但无依据”的 model 级记录并重生成，不是错误修复。
- 耗时：约 30 分钟（自报，未精确计时）。
- 停止原因：全部窗口与全篇校正完成；关系与组判断完成；无新增证据需要继续补查。

## 5. 没有做的事

- 独立语义审查：**not_run**（本文件是生成方自检，不能替代独立评审）。
- 形式证明（精化充分性/完整性）：**not_run**；场景检查只是编制者的分析假设。
- 人工接受：**pending**；模型 `review.status` 为 pending，未替用户采纳。
- 未联网、未读取开发参考/基线/其他 run 目录；未参考任何历史目标、关系或评分。
