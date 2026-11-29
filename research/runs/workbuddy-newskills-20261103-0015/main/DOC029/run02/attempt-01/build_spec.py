# -*- coding: utf-8 -*-
"""构建 spec.json：语义内容由本会话编制，脚本只做结构组装与引文精确性自检。"""
import json, os, sys

TASK = os.path.dirname(os.path.abspath(__file__))
src = json.load(open(os.path.join(TASK, "source", "DOC029.json"), encoding="utf-8"))
TURN = {t["source_id"]: t["text"] for t in src["turns"]}

def ev(sid, quote, role="basis"):
    return {"source_id": sid, "quote": quote, "role": role}

C = []
def cand(cid, stmt, modality, origin, items, context=None, pass_id="P1"):
    C.append({"candidate_id": cid, "statement": stmt, "actor": "Stakeholder",
              "modality": modality, "context": context or [], "origin": origin,
              "pass_id": pass_id, "evidence": items})

cand("C001", "Netflix is the stakeholder's streaming platform of choice and is used more than other video streaming apps.",
     "plain preference statement", "explicit",
     [ev("DOC029:T005", "So my streaming platform of choice is Netflix")])
cand("C002", "The stakeholder uses Netflix roughly 3 to 4 hours per week but not daily, because of work and homework.",
     "reported usage fact with hedge ('I'd say')", "explicit",
     [ev("DOC029:T007", "I don't use it daily, mainly because of like other work and homeworks")])
cand("C003", "The stakeholder's viewing purpose is a mix of entertainment and informational, with docuseries and comedy shows as favourite genres.",
     "reported preference", "explicit",
     [ev("DOC029:T009", "it's a mix of entertainment and informational")])
cand("C004", "The stakeholder prefers Netflix because it offers a large amount of personalized content that seems tailored to their needs and to what they are in the mood for that day.",
     "preference with stated reason", "explicit",
     [ev("DOC029:T013", "I think Netflix offers a large amount of personalized content for me"),
      ev("DOC029:T013", "It seems to be very tailored to my needs. And what I'm like in the mood for today.")])
cand("C005", "The stakeholder values not having to click a lot of buttons to start a movie while eating, which makes the app convenient to use.",
     "stated reason for preference ('I guess that's why I prefer it')", "explicit",
     [ev("DOC029:T013", "I don't have to click a lot of buttons to get started to watch a movie while I'm having my meal")])
cand("C006", "The home screen shows a banner (title, description, play and more-info buttons), filter options (home, TV shows, movies, new and popular, my list), a search bar, profile switching, recommendation rows and genre rows.",
     "description of the current interface", "explicit",
     [ev("DOC029:T017", "it shows with a title along with a little description about the movie or the show and a play button and a more info button"),
      ev("DOC029:T017", "it also offers a search bar which helps me navigate through any of the specific movie titles or specific shows that I wanna watch")])
cand("C007", "The stakeholder likes the continue-watching carousel: it lets them resume an unfinished title quickly and shows how much of the episode is completed and at what timestamp.",
     "positive evaluation ('very helpful feature that I like')", "explicit",
     [ev("DOC029:T017", "this is a very helpful feature that I like about Netflix is that right where I left off they I'm able to get back into it in like a very short amount of time in a very convenient manner"),
      ev("DOC029:T017", "it will show me how much of the episode I have already completed, and at what timestamp I am at")])
cand("C008", "The title modal contains a 'more like this' section showing similar shows, and the app gives multiple show options so the user can pick what to watch.",
     "positive evaluation ('where Netflix shines')", "explicit",
     [ev("DOC029:T021", "a section called more like this"),
      ev("DOC029:T021", "It gives me options of multiple shows to watch so I can select my pick whatever I want to watch")])
cand("C009", "The stakeholder believes Netflix considers what they like and have watched and what genres they would like in the future.",
     "belief stated with 'I think'", "explicit",
     [ev("DOC029:T023", "it considers what I like to watch what I have watched. And what kind of genres would I like in the future")])
cand("C010", "Pain point: streaming platforms churn titles based on contracts, so a title saved to My List can be gone when the user returns; the user then cannot tell which platform has it and may have to buy another subscription; the stakeholder thinks this can be handled well.",
     "complaint plus weak remedy hint ('can be handled')", "explicit",
     [ev("DOC029:T025", "whenever I get the time to watch it and go back sometimes is not on Netflix. so I have trouble finding on which platform is it on? Or I have to buy a new subscription for a platform.")])
cand("C011", "Suggestion: start recommending the videos in the user's list about one month before they are removed, so the user can prioritize and watch them before removal.",
     "suggestion offered explicitly ('if I may')", "explicit",
     [ev("DOC029:T029", "They can start recommending me the videos that I wanna watch that are in my list start recommending me like one month before they get removed."),
      ev("DOC029:T029", "So I can prioritize what I want to watch and based on that, I can start watching the videos that want to get churned")])
cand("C012", "Expected benefit: the user does not have to spend money watching titles shortly after they were on Netflix or hold another platform's subscription.",
     "expected benefit stated as result", "explicit",
     [ev("DOC029:T029", "I don't have to like burn a lot of cash for watching movies that were a little time ago on Netflix")])
cand("C013", "The stakeholder confirms the pre-removal recommendation idea would be very helpful for them.",
     "explicit confirmation ('very helpful')", "explicit",
     [ev("DOC029:T031", "I think that would be very helpful for me.")])
cand("C014", "Suggestion: offer a recommendation carousel holding only selective 2-3 minute clips of shows, with a diverse range of genres, so an undecided user can go straight to the clips and decide whether a show suits them.",
     "suggestion with 'can start offering'", "explicit",
     [ev("DOC029:T033", "Netflix itself can start offering me a recommendation carousel"),
      ev("DOC029:T033", "selective clip of a show that is only 2, 3"),
      ev("DOC029:T033", "so that if I want to try a new show, I can like straight away, go to those clips and decide if that suits me")])
cand("C015", "After the clip, provide a play option so the user can directly jump back into the show they want to watch.",
     "suggestion ('can probably provide')", "explicit",
     [ev("DOC029:T033", "and if I want to watch them, then over there, Netflix can probably provide me with a play option, and I can directly jump back to the show that I wanna watch")])
cand("C016", "The idea is borrowed from the stakeholder's own YouTube habit of watching two or three minute clips to decide what to watch.",
     "self-reported habit and source of the idea", "explicit",
     [ev("DOC029:T033", "I go to Youtube. I just type, the show that I want to watch")])
cand("C017", "The preview can be a carousel whose clip starts playing when the user hovers on a banner, showing a roughly two minute preview of the show.",
     "answer to the interviewer's clarification ('can be a carousal')", "explicit",
     [ev("DOC029:T035", "Can be a carousal. Yeah, it can be a carousal, like, if I hover")])
cand("C018", "The feature would help bridge the friction between Netflix and YouTube, because the user currently has to go to another app for a preview.",
     "asserted benefit ('would help bridge')", "explicit",
     [ev("DOC029:T037", "that would help bridge the friction between Netflix and Youtube")])
cand("C019", "The feature can help reduce Netflix's churn rate.",
     "asserted benefit ('can help')", "explicit",
     [ev("DOC029:T037", "this feature can help reduce the churn rate of Netflix also retain the users")])
cand("C020", "The feature retains users and keeps them on the platform itself; the stakeholder confirms user retention when the interviewer checks.",
     "asserted benefit plus explicit confirmation", "explicit",
     [ev("DOC029:T037", "So yeah, it can help the user stay on the platform itself."),
      ev("DOC029:T039", "User retention, of course. Yes, correct.")])
cand("C021", "There are a few small bugs here and there that Netflix can refine, which the stakeholder immediately downplays as not game-changing.",
     "soft suggestion heavily hedged", "explicit",
     [ev("DOC029:T041", "There are a few bugs here and there that they can refine upon, but it's like totally small things.")])
cand("C022", "The personalized recommendation on Mother's Day surfaced a suitable film for the user's mother and impressed the stakeholder.",
     "positive experience report", "explicit",
     [ev("DOC029:T043", "they knew that it was mother's day, and they somehow they identified oh. personalized movie for my mother.")])
cand("C023", "The stakeholder was impressed by how smart the recommendation system is.",
     "positive evaluation", "explicit",
     [ev("DOC029:T045", "I was really impressed with its recommendation system. How how smart it was.")])
cand("C024", "Netflix has been consistent with its software and its recommendation engine over the six years the stakeholder has used it.",
     "reported observation", "explicit",
     [ev("DOC029:T047", "Netflix has been very consistent with software. It has been very consistent with its recommendation engine.")])
cand("C025", "Everything around Netflix feels very familiar to the stakeholder, which is one reason they stay stuck to the platform.",
     "stated reason for staying", "explicit",
     [ev("DOC029:T047", "everything around Netflix seems very familiar to me. That's 1 of the reasons why I think I am very stuck to the platform.")])
cand("C026", "Netflix recently introduced games; the stakeholder does not use that feature and does not know how good it is.",
     "reported fact with explicit non-use", "explicit",
     [ev("DOC029:T047", "introducing games. I, personally don't use that feature, so I don't know how good it is")])
cand("C027", "The stakeholder thinks they would start using the games more because the preview looks super cool.",
     "tentative personal intention ('I think I would')", "explicit",
     [ev("DOC029:T049", "I think I would start using it more because the preview looks super cool.")])
cand("C028", "The games have a mixed appeal and are designed to grab a broader audience across genres.",
     "observation about design intent", "explicit",
     [ev("DOC029:T051", "I think they are designed to grab a broader audience.")])
cand("C029", "The stakeholder might start playing the games and try them once in a while.",
     "hedged personal intention ('might')", "explicit",
     [ev("DOC029:T053", "I think I might start playing them. I might try them once in a while.")])

G = []
def goal(gid, stmt, context, origin, items, label, rationale, sp=None, inf=None):
    G.append({"candidate_id": gid, "statement": stmt, "actor": "Stakeholder",
              "context": context, "origin": origin, "inference": inf, "evidence": items,
              "judgment": {"label": label, "rationale": rationale,
                           "supported_parts": sp or [], "unsupported_parts": [],
                           "assumptions": [], "reasoning_steps": []}})

goal("G001",
     "Recommend the titles saved in the user's list about one month before they are removed from the catalogue, so the user can prioritise and watch them before removal instead of paying for another subscription.",
     ["Offered as the stakeholder's own suggestion ('So I have a suggestion, if I may')",
      "The lead time is stated loosely as 'like one month'"],
     "explicit",
     [ev("DOC029:T029", "They can start recommending me the videos that I wanna watch that are in my list start recommending me like one month before they get removed."),
      ev("DOC029:T029", "So I can prioritize what I want to watch and based on that, I can start watching the videos that want to get churned"),
      ev("DOC029:T031", "I think that would be very helpful for me.")],
     "direct",
     "原句直接给出建议的动作（在下架前约一个月开始推荐片单中的内容）、时间（one month before）、对象（my list）与目的（prioritize、在下架前看完、不必另付费订阅）；T031 确认其有用。强度保留为建议，未升级为已承诺需求。")
goal("G002",
     "Offer a recommendation carousel of selective 2-3 minute preview clips spanning diverse genres, so that an undecided user can decide whether a new show suits them.",
     ["Clip starts playing when the user hovers on a banner",
      "Clips may be funny, suspenseful or cliffhanger; the idea is modelled on the user's YouTube habit"],
     "explicit",
     [ev("DOC029:T033", "Netflix itself can start offering me a recommendation carousel"),
      ev("DOC029:T033", "selective clip of a show that is only 2, 3"),
      ev("DOC029:T033", "so that if I want to try a new show, I can like straight away, go to those clips and decide if that suits me"),
      ev("DOC029:T035", "Can be a carousal. Yeah, it can be a carousal, like, if I hover")],
     "direct",
     "原句明确给出方式（recommendation carousel、只放 selective clip、2-3 分钟）、多样性（diverse range of genres）与目的（decide if that suits me）；T035 补足轮播与悬停播放的方式，均在同一话题的连续问答中。")
goal("G003",
     "Provide a play option on the preview clip that takes the user directly into the full show they want to watch.",
     ["Applies when the user decides, after the clip, that they want to watch the show"],
     "explicit",
     [ev("DOC029:T033", "and if I want to watch them, then over there, Netflix can probably provide me with a play option, and I can directly jump back to the show that I wanna watch")],
     "direct",
     "原句直接要求广告/预览处提供 play option 并直接跳入正片，主体、对象与结果一致，条件（想看时才用）已写入 context。")
goal("G004",
     "Keep undecided users on Netflix and reduce the platform's churn rate instead of losing them to another site such as YouTube.",
     ["Stated as the stakeholder's expectation ('can help'), not a measured commitment",
      "Beneficiary is the platform (Netflix), reported by the stakeholder"],
     "explicit",
     [ev("DOC029:T037", "this feature can help reduce the churn rate of Netflix also retain the users"),
      ev("DOC029:T037", "So yeah, it can help the user stay on the platform itself."),
      ev("DOC029:T037", "that would help bridge the friction between Netflix and Youtube"),
      ev("DOC029:T039", "User retention, of course. Yes, correct.")],
     "direct",
     "受访者连续两轮明确说出该结果（reduce churn、retain users、stay on the platform），并在 T039 当面确认 user retention；强度为“can help”的预期效果，已在 context 注明不是已量化承诺。")
goal("G005",
     "Keep the route from opening the app to playing a movie short enough that the user can start watching with very few clicks while having a meal.",
     ["Maintenance of a currently reported quality, not a new build request"],
     "inferred",
     [ev("DOC029:T013", "I don't have to click a lot of buttons to get started to watch a movie while I'm having my meal")],
     "inferred",
     "原文只作为偏好理由出现（'so it feels very convenient to use. I guess that's why I prefer it'），没有“应该保持”的显式要求；维持意图由“这正是我选它的原因”正向推出，故判 inferred，并保留强度为维持现状而非新增强制指标。",
     inf={"basis_candidate_ids": ["G005"], "reason": "把该质量当作偏好成因，推断受访者希望其延续。", "assumptions": ["受访者的偏好理由可作为维持该质量的依据"]})
goal("G006",
     "Keep letting the user resume an unfinished title from the continue-watching carousel at the exact timestamp, showing how much of the episode has already been watched.",
     ["Maintenance of a currently reported quality, not a new build request"],
     "inferred",
     [ev("DOC029:T017", "this is a very helpful feature that I like about Netflix is that right where I left off they I'm able to get back into it in like a very short amount of time in a very convenient manner"),
      ev("DOC029:T017", "it will show me how much of the episode I have already completed, and at what timestamp I am at")],
     "inferred",
     "原文对“继续观看 + 时间点 + 已完成进度”给出明确的正面评价（very helpful feature that I like），据此推断维持意图；未出现显式“要保持”，故不判 direct。",
     inf={"basis_candidate_ids": ["G006"], "reason": "由明确喜好推断维持该行为与信息展示。", "assumptions": ["正面评价可支撑维持意图"]})
goal("G007",
     "Keep presenting personalized recommendations matched to what the user has watched and likes, including a 'more like this' list of similar titles and several options to choose from.",
     ["Maintenance of a currently reported quality, not a new build request",
      "Includes the personalised genre rows and the Mother's Day recommendation as instances"],
     "inferred",
     [ev("DOC029:T013", "It seems to be very tailored to my needs. And what I'm like in the mood for today."),
      ev("DOC029:T021", "a section called more like this"),
      ev("DOC029:T021", "It gives me options of multiple shows to watch so I can select my pick whatever I want to watch"),
      ev("DOC029:T023", "it considers what I like to watch what I have watched. And what kind of genres would I like in the future"),
      ev("DOC029:T043", "they knew that it was mother's day, and they somehow they identified oh. personalized movie for my mother.")],
     "inferred",
     "四处原句都在描述并称赞现有推荐效果（tailored、more like this、multiple options、mother's day），没有形如“必须继续”的要求；维持意图由连续的正面评价推断，且未加入任何阈值或新指标。",
     inf={"basis_candidate_ids": ["G007"], "reason": "多处正面评价指向同一现有能力，推断维持该推荐质量。", "assumptions": ["反复正面评价视为对该能力的持续期望"]})
goal("G008",
     "Keep the interface and the recommendation experience consistent and familiar over time so that the user stays with the platform.",
     ["Maintenance of a currently reported quality, not a new build request"],
     "inferred",
     [ev("DOC029:T047", "Netflix has been very consistent with software. It has been very consistent with its recommendation engine."),
      ev("DOC029:T047", "everything around Netflix seems very familiar to me. That's 1 of the reasons why I think I am very stuck to the platform.")],
     "inferred",
     "原文把“一致/熟悉”作为留在平台的原因，属状态型维持意图的推断；未提出具体的一致性指标，也没有禁止新增功能，故不写成硬性约束。",
     inf={"basis_candidate_ids": ["G008"], "reason": "由“一致性/熟悉是我留下的原因”推断维持该状态。", "assumptions": ["受访者陈述的留下原因可视为希望延续的状态"]})

decisions = {
    "relations": [
        {"relation_id": "R1", "source_id": "G002", "target_id": "G004", "type": "contribution",
         "status": "supported", "conditions": ["仅当用户在预览片段后决定继续观看时"],
         "assumptions": ["片段预览能减少用户为决定是否观看而转去其他站点"],
         "rationale": "原文把“这个功能”直接与降低流失率、留住用户相连，预览片段是有帮助的手段，但原文未主张其单独足以留住用户。",
         "evidence_ids": [],
         "evidence_quotes": [ev("DOC029:T037", "this feature can help reduce the churn rate of Netflix also retain the users")]},
        {"relation_id": "R2", "source_id": "G003", "target_id": "G004", "type": "contribution",
         "status": "supported", "conditions": ["用户在片段后被引导直接进入正片"],
         "assumptions": ["留在本平台内完成观看可减少转向其他应用"],
         "rationale": "播放选项让用户不必离开平台即可开始观看，原文用“it can help the user stay on the platform itself”表述该帮助，属有帮助而非充分保证。",
         "evidence_ids": [],
         "evidence_quotes": [ev("DOC029:T037", "So yeah, it can help the user stay on the platform itself.")]},
        {"relation_id": "R3", "source_id": "G002", "target_id": "G003", "type": "precedes",
         "status": "supported", "conditions": ["仅当片段让用户产生观看意愿"],
         "assumptions": [],
         "rationale": "原文的先后是“先用片段决定是否想看，再点播放进入正片”，两个结果在同一叙述中顺序明确；此处只记录先后，不表示因果或精化。",
         "evidence_ids": [],
         "evidence_quotes": [ev("DOC029:T033", "And then I can decide if I want to watch them. and if I want to watch them, then over there, Netflix can probably provide me with a play option")]},
    ],
    "groups": [
        {"group_id": "GR1", "parent_id": "G004", "child_ids": ["G002", "G003"], "kind": "and",
         "status": "proposed", "completeness": "partial",
         "rationale": "把预览片段与播放入口作为“留住犹豫用户”的候选分解：两者都帮助留在平台内完成决定与观看，但原文只主张有帮助，且流失另有内容下架、订阅成本等原因，不能声称整组充分。",
         "assumptions": ["用户流失主要由“决定看什么”的摩擦造成"],
         "evidence_ids": [],
         "evidence_quotes": [ev("DOC029:T037", "this feature can help reduce the churn rate of Netflix also retain the users")],
         "relation_ids": ["R1", "R2"],
         "checks": [
             {"kind": "normal", "origin": "analysis_assumption",
              "scenario": "用户犹豫看什么，在 Netflix 内看 2 分钟片段后决定观看并用播放选项进入正片，全程未离开平台。",
              "outcome": "supports", "rationale": "该场景下两个子目标都发挥作用，符合原文描述的期望路径。", "evidence_ids": []},
             {"kind": "exception", "origin": "analysis_assumption",
              "scenario": "用户想看的片单内容因合约到期已下架，或用户因价格与内容库转向其他平台。",
              "outcome": "counterexample", "rationale": "片段预览与播放入口对“内容已不在库内”和“价格因素”无作用，说明该组不构成留住用户的充分条件（原文 T025 即给出内容下架的流失诱因）。", "evidence_ids": []}]}
    ],
    "questions": [
        {"target_type": "goal", "target_id": "G001",
         "message": "原文只提出下架前提前推荐，没有回答“用户想知道内容现在在哪个平台”的诉求（T025）；是否需要把跨平台查找也列为目标？"},
        {"target_type": "group", "target_id": "GR1",
         "message": "若要把 GR1 升为成立精化组，需要受访者或业务方确认“决定看什么”的摩擦是流失主因，且片段+播放足以覆盖该原因；当前异常场景（内容下架、价格）未有对策。"},
        {"target_type": "goal", "target_id": "G004",
         "message": "降流失是平台层面的结果，受访者只以“can help”表述；是否应作为涉众目标而非业务假设，需确认。"},
        {"target_type": "model", "target_id": "DOC029-goal-model",
         "message": "全部材料来自单一 Netflix 用户的一次访谈，维持型目标（G005-G008）均由正面评价推断，缺少第二个受访者或明确“要保持”的表述。"}],
    "reassessments": []
}

review_questions = [
    {"candidate_ids": ["G001"], "question": "“like one month before”是固定提前量还是举例？", "reason": "原文用 like 弱化，可能只是示意而非可验收的时限。"},
    {"candidate_ids": ["G005", "G006", "G007", "G008"], "question": "这些是“现有能力被称赞”还是“希望继续保留的要求”？", "reason": "原文无显式维持要求，四项目标均按正面评价推断为维持意图，需人工确认是否作为需求保留。"},
    {"candidate_ids": ["G004"], "question": "降流失/留存是否属于受访者本人的目标，还是其对平台收益的推测？", "reason": "受访者以“can help”表述平台收益，未说明自身责任或验收方式。"},
    {"candidate_ids": ["G002"], "question": "预览片段是否需要覆盖所有类型（喜剧、悬疑、悬念结尾）还是仅需多样性？", "reason": "原文先给“diverse range of genres”，随后举例 funny/suspenseful/cliffhanger，未说明是否必须全部具备。"},
]

ledger = {
    "model": "unknown", "temperature": "unknown", "budget": "1 initial pass + <=2 repair rounds",
    "usage": "unknown",
    "skill_revision": "a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
    "prompt_revision": "task-prompt-v1",
    "planned_passes": 1,
    "stop_reason": "完成一次全篇基础提取（27 窗全覆盖）与全篇校正；关联与精化组判断已逐项执行，未再追加补查轮次。",
    "passes": [{"pass_id": "P1", "kind": "initial", "context": "isolated", "status": "completed",
                "window_results": [{"window_id": "DOC029:W%04d" % (i + 1), "status": "processed", "reason": ""} for i in range(27)]}],
    "full_context_review": {"status": "completed",
                            "reason": "逐轮回看全部 56 轮：核对 T017 长段内的指代（they/it 指 Netflix 界面）、T013/T015 的偏好理由、T025-T029-T031 的痛点—建议—确认链条、T033-T035 的方式澄清、T037-T039 的收益确认，以及 T041 对“小 bug”的自我弱化与 T047-T053 对游戏功能的非使用立场；未发现与已建目标相反的表述。"},
    "entries": [],
    "source_checks": []
}

D = {
 "C001": ("exclude", [], "使用现状与平台偏好（'my streaming platform of choice'），用于解释为何以 Netflix 为对象，本身不是期望达到的结果。"),
 "C002": ("exclude", [], "每周 3-4 小时的使用量是背景事实，未提出任何关于时长或频率的要求。"),
 "C003": ("exclude", [], "观看目的与类型偏好属口味背景，未转化为对系统的要求（不据此造“必须提供纪录片”类目标）。"),
 "C004": ("merge", ["G007"], "与 C008/C009/C022 同指现有推荐个性化，“tailored to my needs and my mood”并入 G007 的推荐相关性表述。"),
 "C005": ("keep", ["G005"], "保留为独立的质量/维持目标：低点击启动并对应“边吃饭边看”的情境。"),
 "C006": ("exclude", [], "界面组成是现状描述（banner、筛选、搜索、切换资料、类型行），无独立期望结果；其中被称赞的低点击启动与续播已分别由 C005、C007 承接。"),
 "C007": ("keep", ["G006"], "续播与进度/时间点信息有明确正面评价，单独成目标，避免与推荐相关性混淆。"),
 "C008": ("keep", ["G007"], "“more like this + 多个选项”是推荐个性化的核心机制，作为 G007 的主候选。"),
 "C009": ("merge", ["G007"], "同一推荐能力的信念性描述（考虑已看、喜好与未来类型），并入 G007。"),
 "C010": ("merge", ["G001"], "内容下架造成的痛点及其“可以处理好”的方向由 G001 承接；其中“想知道内容在哪个平台”的部分未提出方案，另以 question 记录。"),
 "C011": ("keep", ["G001"], "下架前约一个月推荐片单内容是明确建议，含时间、对象与目的，作为 G001 主体。"),
 "C012": ("merge", ["G001"], "“不必另花钱/另订阅”是 G001 的预期结果，并入其 statement 的结果部分。"),
 "C013": ("merge", ["G001"], "对同一建议的确认（very helpful），并入 G001 证据，不另立目标。"),
 "C014": ("keep", ["G002"], "短片段轮播是可独立实现的能力，作为 G002 主体，保留 2-3 分钟与类型多样两个限定。"),
 "C015": ("keep", ["G003"], "从片段直接进入正片是可独立满足的另一结果（片段存在但无播放入口仍不满足），单列为 G003。"),
 "C016": ("exclude", [], "YouTube 习惯只说明想法来源，属背景；其方式内容已由 C014/C017 承接。"),
 "C017": ("merge", ["G002"], "悬停即播放 2 分钟预览是 G002 的具体交互方式，写入 G002 的 context，不另立节点。"),
 "C018": ("merge", ["G004"], "“弥合 Netflix 与 YouTube 之间的摩擦”与降流失/留存是同一预期结果的不同说法，并入 G004。"),
 "C019": ("keep", ["G004"], "降低流失率是明确的预期结果，作为 G004 主体。"),
 "C020": ("merge", ["G004"], "留住用户/留在平台与 T039 的确认同指 G004，合并以免重复节点。"),
 "C021": ("exclude", [], "说话者随即自我弱化为“totally small things”“not a game changing thing”，未指出任何具体缺陷或结果，作为背景记录，不构成可核验目标。"),
 "C022": ("merge", ["G007"], "母亲节推荐是个性化推荐的一个实例，并入 G007 证据，不另建固定节日目标。"),
 "C023": ("merge", ["G007"], "对推荐系统“聪明”的评价与 C004/C008 同指现有推荐质量，并入 G007。"),
 "C024": ("keep", ["G008"], "长期一致性（软件与推荐引擎）是维持型目标的主体依据。"),
 "C025": ("merge", ["G008"], "“熟悉因而留在平台”与一致性同指一个维持状态，并入 G008。"),
 "C026": ("exclude", [], "游戏功能的引入是平台现状，受访者明确未使用、不了解，未形成要求。"),
 "C027": ("exclude", [], "“I think I would start using it more”是个人试探性意愿，未提出对游戏的期望结果，强度不足。"),
 "C028": ("exclude", [], "对游戏设计面向广泛受众的观察，属描述性事实，无涉众期望。"),
 "C029": ("exclude", [], "“might try them once in a while”为高度不确定的个人尝试意愿，非系统要求。"),
}
for cid, (disp, goals, reason) in D.items():
    ledger["entries"].append({"candidate_id": cid, "disposition": disp, "final_goal_ids": goals, "reason": reason})

CH = [
 ("S1", ["DOC029:T013"], "I think Netflix offers a large amount of personalized content for me", ["C004"], ["G007"], "represented", "个性化与“贴合需求/当下心情”在 G007 中承接。"),
 ("S2", ["DOC029:T013"], "I don't have to click a lot of buttons to get started to watch a movie while I'm having my meal", ["C005"], ["G005"], "represented", "低点击启动与边吃饭情境完整保留在 G005。"),
 ("S3", ["DOC029:T017"], "it will show me how much of the episode I have already completed, and at what timestamp I am at", ["C007"], ["G006"], "represented", "续播、已完成进度与时间点均写入 G006。"),
 ("S4", ["DOC029:T021"], "It gives me options of multiple shows to watch so I can select my pick whatever I want to watch", ["C008"], ["G007"], "represented", "“more like this + 多选项”进入 G007，未被压成单一推荐。"),
 ("S5", ["DOC029:T025"], "so I have trouble finding on which platform is it on? Or I have to buy a new subscription for a platform.", ["C010"], ["G001"], "represented", "痛点中“另买订阅”的结果由 G001 承接；“内容在哪个平台”未获方案，见 decisions.questions。"),
 ("S6", ["DOC029:T029"], "start recommending me like one month before they get removed", ["C011"], ["G001"], "represented", "提前量与“片单内内容”均保留，未改成固定阈值。"),
 ("S7", ["DOC029:T033"], "and if I want to watch them, then over there, Netflix can probably provide me with a play option, and I can directly jump back to the show that I wanna watch", ["C015"], ["G003"], "represented", "播放入口与直接进入正片独立成 G003。"),
 ("S8", ["DOC029:T037"], "So yeah, it can help the user stay on the platform itself.", ["C020"], ["G004"], "represented", "留存结果进入 G004，保留“can help”的效果强度。"),
 ("S9", ["DOC029:T041"], "There are a few bugs here and there that they can refine upon, but it's like totally small things.", ["C021"], [], "excluded", "无具体缺陷对象且被本人弱化，排除但有记录。"),
 ("S10", ["DOC029:T047"], "everything around Netflix seems very familiar to me", ["C025"], ["G008"], "represented", "熟悉/一致性作为维持目标 G008。"),
 ("S11", ["DOC029:T049"], "I think I would start using it more because the preview looks super cool.", ["C027"], [], "excluded", "个人试探性意愿，未构成对系统的期望结果。"),
 ("S12", ["DOC029:T005"], "So my streaming platform of choice is Netflix", ["C001"], [], "excluded", "平台偏好背景，非目标。"),
]
for cid_, sids, q, cans, gs, out, reason in CH:
    ledger["source_checks"].append({"check_id": cid_, "evidence_candidates": [{"source_id": s, "quote": q} for s in sids],
                                    "candidate_ids": cans, "final_goal_ids": gs, "outcome": out, "reason": reason})

spec = {
 "document_id": "DOC029",
 "raw_candidates": C,
 "goals": G,
 "review_questions": review_questions,
 "limitations": [
   "材料为单次访谈转写，只有一名 Netflix 用户的视角；平台侧动机（流失率等）仅由该用户推断。",
   "转写稿存在识别噪声（如 '3 to 4Â h'、'churn the videos and cities'），涉及这些片段的表述只引用语义可辨的部分。",
   "原文未给出任何量化验收指标，目标中不填阈值。",
   "受访者对多项现有功能的评价以喜好/称赞形式出现，是否存在维持要求需人工确认。"],
 "ledger": ledger,
 "decisions": decisions,
}

# 引文逐字符自检
bad = []
for c in C:
    for e in c["evidence"]:
        if e["quote"] not in TURN[e["source_id"]]:
            bad.append((c["candidate_id"], e["source_id"], e["quote"]))
for g in G:
    for e in g["evidence"]:
        if e["quote"] not in TURN[e["source_id"]]:
            bad.append((g["candidate_id"], e["source_id"], e["quote"]))
for r in decisions["relations"]:
    for e in r["evidence_quotes"]:
        if e["quote"] not in TURN[e["source_id"]]:
            bad.append((r["relation_id"], e["source_id"], e["quote"]))
for gr in decisions["groups"]:
    for e in gr["evidence_quotes"]:
        if e["quote"] not in TURN[e["source_id"]]:
            bad.append((gr["group_id"], e["source_id"], e["quote"]))
for s in ledger["source_checks"]:
    for e in s["evidence_candidates"]:
        if e["quote"] not in TURN[e["source_id"]]:
            bad.append((s["check_id"], e["source_id"], e["quote"]))

if bad:
    for b in bad:
        print("QUOTE_NOT_FOUND", b)
    sys.exit(1)

json.dump(spec, open(os.path.join(TASK, "spec.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("ok candidates=%d goals=%d relations=%d groups=%d" % (len(C), len(G), len(decisions["relations"]), len(decisions["groups"])))
