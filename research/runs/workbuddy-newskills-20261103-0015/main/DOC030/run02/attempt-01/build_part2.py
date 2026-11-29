# -*- coding: utf-8 -*-
"""在 spec.partial.json 上补齐 ledger / relations / groups / questions，输出 spec.json。"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
data = json.loads((BASE / "source" / "DOC030.json").read_text(encoding="utf-8"))
TURNS = {t["source_id"]: t["text"] for t in data["turns"]}
SPEC = json.loads((BASE / "spec.partial.json").read_text(encoding="utf-8"))
GOAL_IDS = [g["candidate_id"] for g in SPEC["goals"]]
CAND_IDS = [c["candidate_id"] for c in SPEC["raw_candidates"]]

errs = []


def ev(sid, quote, role="basis"):
    if quote not in TURNS[sid]:
        errs.append((sid, quote))
    elif TURNS[sid].count(quote) > 1:
        errs.append((sid, "AMBIGUOUS " + quote))
    return {"source_id": sid, "quote": quote, "role": role}


# ---------------- 覆盖记录：每个候选恰好一条 ----------------
ENTRIES = [
    ("C001", "exclude", [], "描述的是中学阶段为升学比赛练题的过去动机；无当前意图，也不是现状维持要求。"),
    ("C002", "merge", ["G007"], "“主要为了面试练题”与 G007（拿工作为主要目的）是同一目的的复述，合并保留目的，不另立多平台目标。"),
    ("C003", "keep", ["G001"], "保留平台选择及理由（公司面试题取自 LeetCode）。"),
    ("C004", "keep", ["G002"], "保留与朋友讨论同一题、共用题号指代的意图。"),
    ("C005", "keep", ["G003"], "保留用 GeeksForGeeks 看更详尽题解的用途与触发条件。"),
    ("C006", "keep", ["G004"], "保留朋友发题号后练原题以准备面试的意图，与 G002 的“共同讨论”目的不同。"),
    ("C007", "merge", ["G002"], "描述不同平台时的替代代价，属 G002 同一意图的支撑与理由，不另立目标。"),
    ("C008", "keep", ["G005"], "保留 NeetCode 精简清单（面试更常考）的练习意图。"),
    ("C009", "keep", ["G006"], "保留用 LeetCode 随机自测、发现新题与新算法的意图。"),
    ("C010", "keep", ["G007"], "保留“主要目的就是拿到工作”的总体目的。"),
    ("C011", "keep", ["G008"], "保留练好编程能力以用于学业与入职后工作的意图。"),
    ("C012", "keep", ["G009"], "保留按分类设里程碑、练完该分类全部题目的意图。"),
    ("C013", "keep", ["G010"], "保留每日 10 题以上的数量与三项条件（面试季、心情、脑力与时间）。"),
    ("C014", "keep", ["G011"], "保留 refresher 情境下 2 道 easy/medium 题及“避免生疏”的目的。"),
    ("C015", "keep", ["G012"], "保留“知道面试临近就每日练”的触发条件与理由。"),
    ("C016", "keep", ["G013"], "保留大块、无干扰、耐心练习的必要条件表述（need to / cannot）。"),
    ("C017", "keep", ["G014"], "保留不熟题型练约一小时后看题解的条件化规则。"),
    ("C018", "keep", ["G015"], "保留约一小时理解题解并自己再试的同一学习动作。"),
    ("C019", "keep", ["G016"], "保留日后回看已学题以防遗忘的意图。"),
    ("C020", "keep", ["G017"], "保留按难度的时间目标（easy 约 10 分钟、medium/hard 20-40 分钟）。"),
    ("C021", "merge", ["G017"], "“时间不与难度完全绑定、只作粗略参考”是对时间目标的限定，并入 G017 的 context/statement，删独立目标可避免同义节点。"),
    ("C022", "keep", ["G018"], "保留超时后多练该分类以改善下次的意图。"),
    ("C023", "keep", ["G019"], "保留专练不熟悉分类的意图。"),
    ("C024", "keep", ["G020"], "保留按心情/脑力选择难度的有情境偏好。"),
    ("C025", "keep", ["G021"], "保留用相似题跳转在同一分类继续练的意图。"),
    ("C026", "keep", ["G022"], "保留只选未做过（无勾选）题目的选择意图。"),
    ("C027", "keep", ["G023"], "保留“提交并检查是否通过”的核心动作；“与他人比较表现”属平台界面描述，未单独成目标，其质量诉求由 G025 承接。"),
    ("C028", "keep", ["G024"], "抱怨强制等待并明确说被拖慢，构成可推断的“小修后立即重交”意愿。"),
    ("C029", "keep", ["G025"], "对 performance 指标失真的判断，构成可推断的“指标应反映代码质量”意愿。"),
    ("C030", "keep", ["G026"], "保留以计时对照自设目标来衡量技能的做法。"),
    ("C031", "keep", ["G027"], "保留“从一开始就提供更多测试用例”的明确愿望及理由。"),
    ("C032", "keep", ["G028"], "保留允许他人补充自定义测试用例的明确愿望。"),
    ("C033", "keep", ["G029"], "保留平台给出每题推荐用时并显示的明确愿望。"),
    ("C034", "keep", ["G030"], "保留以完成题量记录来看进步的现状使用。"),
    ("C035", "keep", ["G031"], "保留面试中更自信、不紧张的状态结果。"),
    ("C036", "keep", ["G032"], "保留练周赛题及其阅读/转化收益。"),
    ("C037", "keep", ["G033"], "保留“能否做出周赛题”作为评估编程能力的另一指标。"),
    ("C038", "merge", ["G032"], "“只取周赛题、不参赛”是对同一练习动作的方式限定（时间固定、环境紧张），并入 G032 的 statement/context，不另立目标。"),
    ("C039", "exclude", [], "描述比赛界面与他人完赛时间可见，属平台机制说明，无自身意图。"),
    ("C040", "exclude", [], "面向新手的建议（从 easy/medium 开始、别慌），不是受访者自身要达成的结果。"),
    ("C041", "exclude", [], "同为对新手关于看题解时机的建议；其自身做法已在 G014/G015 承接，避免重复建点。"),
    ("C042", "exclude", [], "结束致谢，无意图内容。"),
]

# ---------------- 重要片段回查 ----------------
SOURCE_CHECKS = [
    ("S1", "DOC030:T003", "all the companies take questions or variations of the questions from the leetcode", ["C003"], ["G001"], "represented", "平台选择理由被 G001 完整承接（主体、来源、理由一致）。"),
    ("S2", "DOC030:T003", "It's really easy for us to refer to the question. And we can do this to together", ["C004"], ["G002"], "represented", "题号指代 + 共同练习的意图进入 G002；C007 的替代代价作为理由并入。"),
    ("S3", "DOC030:T003", "I mainly use it to find find a like more explained solution", ["C005"], ["G003"], "represented", "GeeksForGeeks 的用途与触发条件（LeetCode 题解不直观）保留。"),
    ("S4", "DOC030:T005", "so I can be more prepared for my interviews", ["C006"], ["G004"], "represented", "“练朋友面试原题以准备自己面试”独立于 G002 的共同讨论，单独承接。"),
    ("S5", "DOC030:T007", "these questions are more popular in in the job interviews", ["C008", "C009"], ["G005", "G006"], "represented", "NeetCode（面试高频清单）与 LeetCode（随机发现）两个不同用途分别承接，未合并。"),
    ("S6", "DOC030:T009", "Oh, so the main purpose is just to get a job", ["C010"], ["G007"], "represented", "总体目的保留为单一根目标，未扩展为求职全过程要求。"),
    ("S7", "DOC030:T011", "I basically just set a milestone that I want to finish all the array questions in this category in the neetcode", ["C012"], ["G009"], "represented", "分类里程碑保留；G022（选未做题）另行承接流程中的选择意图。"),
    ("S8", "DOC030:T013", "usually if my mood is okay, I can do like 10 questions a day or more", ["C013", "C014"], ["G010", "G011"], "represented", "两条不同情境（面试季冲量 / refresher 保手感）分别保留，未合并成一条“每日练习”。"),
    ("S9", "DOC030:T015", "I will practice daily if I know that an interview is coming is coming up", ["C015", "C016"], ["G012", "G013"], "represented", "触发条件（面试临近）与必要条件（大块无干扰时间）分别落在 G012、G013，并用 R10 记录依赖。"),
    ("S10", "DOC030:T017", "So I will go look at the solutions", ["C017", "C018", "C019"], ["G014", "G015", "G016"], "represented", "看题解（条件：不熟题型约一小时）、理解并重试、日后回看三步分别承接，未把步骤压成一条。"),
    ("S11", "DOC030:T019", "target like within, like 20 to 40", ["C020", "C021", "C022"], ["G017", "G018"], "represented", "时间目标与“仅粗略参考”的限定进入同一目标的条件；超时补救动作单独承接。"),
    ("S12", "DOC030:T023", "So I can just practice the categories that I am not familiar with", ["C023", "C024", "C025"], ["G019", "G020", "G021"], "represented", "分类专练、难度择配、相似题跳转三项分别保留。"),
    ("S13", "DOC030:T025", "I will try to find one that I haven't complete to to practice it", ["C026", "C027"], ["G022", "G023"], "represented", "选未做题与提交检查分别承接；界面描述（三面板、比较他人）未造目标。"),
    ("S14", "DOC030:T027", "you are submitting things too quickly", ["C028", "C029"], ["G024", "G025"], "represented", "两处抱怨分别推断为“可立即重交”和“指标应反映代码质量”，并在 judgment 写清推断依据与假设。"),
    ("S15", "DOC030:T029", "So the timer thing is really helpful. If I want to measure my skills", ["C030"], ["G026"], "represented", "计时测量技能单独承接；与 G017 的时间目标区分在“测量”动作。"),
    ("S16", "DOC030:T031", "So I really want it to add more tests like from the start", ["C031", "C032", "C033"], ["G027", "G028", "G029"], "represented", "三项明确愿望（更多初始用例、用户补充用例、推荐用时）分别承接，未合为一条“改进测试体验”。"),
    ("S17", "DOC030:T033", "it really gives me confidence", ["C034", "C035"], ["G030", "G031"], "represented", "题量追踪与面试自信分别承接，并用 R7 记录贡献。"),
    ("S18", "DOC030:T035", "It helps me to gain the reading skills", ["C036", "C037"], ["G032", "G033"], "represented", "周赛题的阅读/转化收益与“作为评估指标”分别保留。"),
    ("S19", "DOC030:T037", "I just pick the problem from the weekly contest, and I don't like enter the contest myself", ["C038"], ["G032"], "represented", "不参赛的原因（固定周日、环境紧张）作为 G032 的条件与方式保留。"),
    ("S20", "DOC030:T043", "definitely start with the easy medium questions", ["C040", "C041"], [], "excluded", "对新手建议，非受访者自身目标；其自身看题解做法已由 G014/G015 承接。"),
    ("S21", "DOC030:T039", "you can see your username on like the leaderboard", ["C039"], [], "excluded", "比赛界面机制描述，无意图，不造目标。"),
]

WINDOWS = ["DOC030:W%04d" % i for i in range(1, 23)]

SPEC["ledger"] = {
    "model": "unknown",
    "temperature": "unknown",
    "budget": "1 initial pass + <=2 repair rounds",
    "usage": "unknown",
    "skill_revision": "a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
    "prompt_revision": "task-prompt-v1",
    "planned_passes": 1,
    "stop_reason": "完成一次基础提取 + 全篇校正；22 个窗口全部处理，补查后未再发现新的有据意图，按预算停止。",
    "passes": [{
        "pass_id": "P1", "kind": "initial", "context": "isolated", "status": "completed",
        "window_results": [{"window_id": w, "status": "processed", "reason": ""} for w in WINDOWS],
    }],
    "full_context_review": {
        "status": "completed",
        "reason": "逐窗捕获后回看全部 46 轮：核对 T002-T005 与 T004-T007 的问答范围（平台选择/题号共享）、T008-T011 的目的与里程碑、T012-T021 的练习节奏与难度标签（含 T018 追问与 T019 澄清、T021 补充）、T022-T027 的功能偏好与流程/障碍、T028-T031 的进度测量与功能愿望、T032-T037 的自信与周赛（含 T037 不参赛的让步原因）、T038-T043 的赛制追问与新手建议；确认 T043 是对他人建议而非自身目标、T001 为过去动机，未发现需新增候选。",
    },
    "entries": [{"candidate_id": c, "disposition": d, "final_goal_ids": g, "reason": r} for c, d, g, r in ENTRIES],
    "source_checks": [{"check_id": cid,
                       "evidence_candidates": [{"source_id": sid, "quote": q}],
                       "candidate_ids": cs, "final_goal_ids": gs,
                       "outcome": oc, "reason": rs} for cid, sid, q, cs, gs, oc, rs in SOURCE_CHECKS],
}

# ---------------- 联系 ----------------
RELATIONS = [
    ("R1", "G001", "G007", "contribution",
     "公司面试题取自 LeetCode，练该平台的题直接服务于拿到工作这一目的；原文未说仅此即可拿到工作。",
     [], ["该联系只表明有帮助，不表明充分。"],
     [ev("DOC030:T003", "all the companies take questions or variations of the questions from the leetcode")]),
    ("R2", "G005", "G007", "contribution",
     "NeetCode 清单题目在面试中更常出现，练清单有助于面试表现，从而服务于求职。",
     [], ["“面试更常考”是受访者判断，未独立验证。"],
     [ev("DOC030:T007", "these questions are more popular in in the job interviews. So I use needcode for this purpose")]),
    ("R3", "G004", "G007", "contribution",
     "练朋友刚被问到的原题，直接提高面试准备度；对拿到工作的帮助是部分贡献。",
     [], ["朋友被问到的题不必然再次出现。"],
     [ev("DOC030:T005", "so I can be more prepared for my interviews")]),
    ("R4", "G003", "G015", "operationalization",
     "找 GeeksForGeeks 上逐步讲算法的题解，是实现“理解题解并重试”这一目的的具体方式；方式不保证理解必然发生。",
     [], ["假设他能读到对应题目的讲解。"],
     [ev("DOC030:T003", "I mainly use it to find find a like more explained solution because on the leetcode platform, like the solutions are told, and the descriptions are not really helpful")]),
    ("R5", "G018", "G017", "contribution",
     "超时后多练同类题，有助于下次落在难度对应的时间目标内；原文明确说“so I can do better next time”。",
     [], [],
     [ev("DOC030:T019", "I will just try to practice more on this category of questions, so I can do better next time")]),
    ("R6", "G029", "G017", "contribution",
     "平台给出每题推荐用时，可校准他自设的难度时间目标（原文说他自己的 20-30 分钟只是个人标准，想看平台方的看法）。",
     [], ["平台推荐用时的口径（如是否按官方难度平均）未知。"],
     [ev("DOC030:T031", "I want to see, like what the legal people think, that how much time it should be on solving")]),
    ("R7", "G030", "G031", "contribution",
     "看到累计完成题量带来信心，直接支持面试中更自信、不紧张；原文用“it really gives me confidence”连接。",
     [], ["信心来源不止题量，原文未称其为唯一来源。"],
     [ev("DOC030:T033", "I have, like 200 questions done like it really gives me confidence")]),
    ("R8", "G027", "G023", "contribution",
     "初始测试用例更多更全，能在提交前就朝正确方向写并推断遗漏，从而支持“提交并检查通过”这一动作；原文说现在必须提交才能发现失败用例。",
     [], ["未声称更多用例即可保证通过。"],
     [ev("DOC030:T031", "we need to submit to to get like a test case that we don't pass")]),
    ("R9", "G009", "G005", "contribution",
     "按分类设里程碑并逐类练完，正是把 NeetCode 精简清单实际练完的方式；原文说该清单每类约 10 题、他逐类练。",
     [], ["若只完成部分分类，则不覆盖整份清单。"],
     [ev("DOC030:T011", "the neetcode just gives me like 10 questions. It summarizes all the array questions. So I just practice those questions")]),
    ("R10", "G013", "G012", "contribution",
     "面试前每日练需要当天留出大块无干扰时间，原文以“you need to”表述该必要条件，故时间块对每日练习有支撑作用。",
     ["当天有可支配的大块时间"], ["时间块是必要条件而非充分条件。"],
     [ev("DOC030:T015", "you need to like allocate a good chunk of the time for you to sit down and go through the practice go through the problems like more patiently")]),
]

SPEC["decisions"]["relations"] = [{
    "relation_id": rid, "source_id": s, "target_id": t, "type": ty,
    "status": "supported", "conditions": cond, "assumptions": asm,
    "rationale": ra, "evidence_ids": [], "evidence_quotes": evs,
} for rid, s, t, ty, ra, cond, asm, evs in RELATIONS]

# ---------------- AND 精化组 ----------------
SPEC["decisions"]["groups"] = [{
    "group_id": "GR1",
    "parent_id": "G005",
    "child_ids": ["G009", "G022"],
    "kind": "and",
    "status": "proposed",
    "completeness": "partial",
    "rationale": "候选组：以“按分类设里程碑练完该分类”与“只挑该分类中未做过的题”共同满足“练完 NeetCode 面试高频清单”。流程语义上二者缺一不可（不做未做题就到不了清单末尾，不按分类就无法对应清单结构），但 G009 只承诺“选中的分类”，未承诺覆盖清单全部分类，且清单会随平台更新，原文未声称这组子目标足以覆盖 G005，故不判 supported/complete。",
    "assumptions": ["NeetCode 清单按分类组织，每类约 10 题（受访者自述）", "清单内容相对稳定"],
    "evidence_ids": [],
    "evidence_quotes": [ev("DOC030:T011", "I basically just set a milestone that I want to finish all the array questions in this category in the neetcode"),
                        ev("DOC030:T025", "I will try to find one that I haven't complete to to practice it")],
    "relation_ids": ["R9"],
    "checks": [
        {"kind": "normal", "origin": "analysis_assumption",
         "scenario": "他选定某一分类，只挑其中未打勾的题逐题做完，直到该分类全部完成。",
         "outcome": "supports",
         "rationale": "在这条路径上，两个子目标确实共同推进父目标：分类完成即清单中该部分被练完。"},
        {"kind": "exception", "origin": "analysis_assumption",
         "scenario": "他只练自己感兴趣的少数分类（如数组、树），或 NeetCode 清单新增了分类而他未跟进。",
         "outcome": "unknown",
         "rationale": "此时子目标仍可分别满足，但父目标（练完面试高频清单）未被覆盖，说明组不保证充分；原文未说明是否要求覆盖所有分类。"},
    ],
}]

# ---------------- 问题 ----------------
QUESTIONS = [
    {"target_type": "group", "target_id": "GR1",
     "message": "GR1 判为 proposed/partial：G009 只覆盖“选中的分类”，异常场景（只练少数分类、清单新增分类）下无法覆盖 G005 的全部面试高频题。是否应把“覆盖清单所有分类”明确为要求，或承认该组只覆盖部分清单？"},
    {"target_type": "goal", "target_id": "G017",
     "message": "时间目标原文两处不一致：T019 说 medium/hard 20–40 分钟，T029 说 medium 20–30、hard 20–40。G017 保留 20–40，G026 保留 20–30；请确认这是“练习预算”与“测量目标”的有意差别，还是同一目标的不同回忆。"},
    {"target_type": "goal", "target_id": "G024",
     "message": "“小修后可立即重交”由 T027 的抱怨推断；原文未说明他要求取消冷却，还是只要求等待更短。平台侧是否真应取消该限制未知。"},
    {"target_type": "goal", "target_id": "G025",
     "message": "“performance 应反映代码质量”中 performance 的具体口径（运行时长分位？内存？）与验收方式原文未定义，仅能确认他反对同码掉分与“只说明算法最优”。"},
    {"target_type": "goal", "target_id": "G007",
     "message": "是否把“拿到工作”作为模型根目标？原文只把它称为练题的主要目的，未涵盖简历、面试表现等求职全过程，作为根目标会暗示其覆盖全部求职需求。"},
    {"target_type": "goal", "target_id": "G032",
     "message": "“不参加正式比赛”被并入 G032 作为方式/条件；若它其实是独立偏好（避免限时压力），需拆为单独目标并另判联系。"},
    {"target_type": "model", "target_id": "DOC030-goal-model",
     "message": "已检查但无充分依据的精化候选（逐条记录，未省略该阶段）：(1) 以 G007 为父、以 G001/G005/G004/G033 等练习目标为子——求职还取决于简历、面试表现等外部条件，原文未声称这些练习共同充分，判不成立；(2) 以 G005 为父、以 G019/G020/G021 为子——这三者是练习方式/难度择配，不是覆盖清单的必要组成，原文无“缺一不可”依据，判不成立；(3) 以 G008 为父、以 G011/G016 为子——保持手感与回看不遗忘只是可能有帮助，原文未声称共同充分，判不成立；(4) G032 与 G033 曾考虑父子或精化——实为同一练习动作与其评价指标，属指标用途而非层级展开，不建组；(5) G024/G025 与 G023——属对平台行为的改进诉求，不是 G023 的组成，不建组。以上均因缺乏显式自述或流程语义上的缺一不可而保留为普通联系或独立目标。"},
]

SPEC["decisions"]["questions"] = QUESTIONS

SPEC["review_questions"] = [
    {"candidate_ids": ["G024", "G025"],
     "question": "这两条由抱怨推断的平台改进诉求，是否应作为目标保留，还是只作为体验问题记录？",
     "reason": "原文为负面评价而非明确请求，推断方向明确但强度未知。"},
    {"candidate_ids": ["G017", "G026"],
     "question": "同一位受访者给出两组不同的按难度时间数字，应以哪组为准？",
     "reason": "T019 与 T029 分别出现在练习节奏与进度测量语境，可能是有意区分，也可能是记忆差异。"},
    {"candidate_ids": ["G002", "G004"],
     "question": "共用题号讨论同一题（G002）与练朋友面试原题（G004）是否应合并为一个目标？",
     "reason": "机制相同（题号共享），但目的分别是共同讨论与面试情报，合并会丢掉其中一个结果。"},
]

SPEC["limitations"] = [
    "原文为英文访谈自动转写，含识别噪声（如 leak code/GreeksForGreeks、meeting 实为 medium、“Â min”含不间断空格、大小写与标点异常）；引用均取可精确匹配的片段，未对原文做规范化。",
    "仅有 Interviewer 与 Stakeholder 两个说话者标签，无时间戳；受访者为单一利益相关者，平台方意图与实现责任未知。",
    "T031 中“legal people”疑指 LeetCode 官方，属字面推断，未作为独立事实使用。",
    "未进行人工确认或独立语义评审；所有判断为生成方自检范围内的判断。",
]

# ---------------- 校验 ----------------
for q in QUESTIONS:
    if q["target_type"] == "goal" and q["target_id"] not in GOAL_IDS:
        errs.append(("question goal id", q["target_id"]))
    if q["target_type"] == "group" and q["target_id"] != "GR1":
        errs.append(("question group id", q["target_id"]))
    if q["target_type"] == "relation" and q["target_id"] not in [r[0] for r in RELATIONS]:
        errs.append(("question relation id", q["target_id"]))
    if q["target_type"] == "model" and q["target_id"] != "DOC030-goal-model":
        errs.append(("question model id", q["target_id"]))
for e in SPEC["ledger"]["entries"]:
    for g in e["final_goal_ids"]:
        if g not in GOAL_IDS:
            errs.append(("entry goal id", g))
assert len(SPEC["ledger"]["entries"]) == len(CAND_IDS), "entries 数量与候选不一致"
assert [e["candidate_id"] for e in SPEC["ledger"]["entries"]] == CAND_IDS, "entries 顺序/集合不一致"
for r in SPEC["decisions"]["relations"]:
    for k in ("source_id", "target_id"):
        if r[k] not in GOAL_IDS:
            errs.append(("relation endpoint", r[k]))

print("errors:", errs)
if errs:
    raise SystemExit(1)

(BASE / "spec.json").write_text(json.dumps(SPEC, ensure_ascii=False, indent=2), encoding="utf-8")
print("spec.json written; goals=%d candidates=%d relations=%d groups=%d" % (
    len(SPEC["goals"]), len(SPEC["raw_candidates"]), len(SPEC["decisions"]["relations"]), len(SPEC["decisions"]["groups"])))
