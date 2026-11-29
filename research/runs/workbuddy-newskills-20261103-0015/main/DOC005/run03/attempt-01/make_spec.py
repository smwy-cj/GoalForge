# -*- coding: utf-8 -*-
"""Build spec.json for DOC005 run03 attempt-01 (content authored by the generation session)."""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
doc = json.loads((ROOT / "source/DOC005.json").read_text(encoding="utf-8"))
texts = {t["source_id"]: t["text"] for t in doc["turns"]}
wins = json.loads((ROOT / "tmp_prepare/source-windows.json").read_text(encoding="utf-8"))["windows"]


def ev(sid, quote, role="basis"):
    if quote not in texts[sid]:
        raise SystemExit(f"QUOTE NOT FOUND {sid}: {quote}")
    n = texts[sid].count(quote)
    if n > 1:
        print(f"WARN ambiguous x{n} {sid}: {quote[:50]}")
    return {"source_id": sid, "quote": quote, "role": role}


R = []  # helper placeholders

raw = []


def cand(cid, stmt, modality, ctx, origin, evidence, actor="Stakeholder", pass_id="P1"):
    raw.append({"candidate_id": cid, "statement": stmt, "actor": actor,
                "modality": modality, "context": ctx, "origin": origin,
                "pass_id": pass_id, "evidence": evidence})


cand("C001", "Keep something playing in the background at all times, including during exam and peak-stress periods.",
     "need (\"I still need to have\")", ["during exams or peak stress the self-rating may drop to 3 or 2"],
     "explicit", [ev("DOC005:T011", "I still need to have something playing in the background at all.")])
cand("C002", "Use music to distract from the stress of the real world and to keep the sense that life is happening.",
     "stated reason/effect (\"it kind of distracts me\")", ["answer to why music is needed at this rate"],
     "explicit", [ev("DOC005:T013", "I think it kind of distracts me from the stress of the real world.")])
cand("C003", "Open the app, go to the playlist section, pick the curated repeat playlist, put it on shuffle and repeat it until the playlist is over.",
     "habitual (about 70% of usage)", ["choice of playlist depends on what is needed at that moment"],
     "explicit", [ev("DOC005:T027", "I put it on shuffle. and then I put it on a repeat once the entire playlist is over.")])
cand("C004", "Use YouTube Music for the roughly 5% of specific mixes that Spotify does not have.",
     "occasional (about 5% of usage)", ["mixes found on the internet that Spotify lacks"],
     "explicit", [ev("DOC005:T031", "Sometimes spotify don't have specific mixes that maybe I find on the Internet or something."),
                  ev("DOC005:T031", "while around 5% is Youtube music.", "context")])
cand("C005", "When feeling a particular way, search by the emotion or by keywords to find a public playlist that matches the feeling exactly.",
     "need (\"I need some songs to find exactly what I'm feeling\")", ["about 15% of usage"],
     "explicit", [ev("DOC005:T033", "I search for either the emotion that I'm feeling or keywords that I feel like someone might have already created a public playlist, too.")])
cand("C006", "When a vision is in mind (dancing, shopping), search popular keywords through playlists and songs and listen through until inspiration strikes.",
     "habitual (about 15% of usage)", ["as a dancer and someone who enjoys shopping"],
     "explicit", [ev("DOC005:T033", "if I have something in mind. and I want to find songs to match the vision I have in my mind. I try to go through different playlists and songs via search with popular keywords, and then I find them, and just listen through and see if inspiration strikes with any one of them.")])
cand("C007", "Discover new songs by searching for a song heard elsewhere, listening to it fully and following similar-song suggestions to judge whether a better song can be found.",
     "habitual", ["discovery usually starts with a small part heard online"],
     "explicit", [ev("DOC005:T055", "I search for that particular song. I try to listen to it fully, and what spotify does is if I hit on next. it plays songs similar to that.")])
cand("C008", "Keep playlists as one of the features without which Spotify would not be complete.",
     "must-have (\"Definitely... without which... isn't complete\")", ["answer to the 3-4 indispensable features question"],
     "explicit", [ev("DOC005:T105", "Definitely. Playlist is one made for use. Another."),
                  ev("DOC005:T105", "So those 3 things are my most important features in spotify.", "context")])
cand("C009", "Keep Made for You as one of the features without which Spotify would not be complete.",
     "must-have", ["the \"Another\" item in the same enumeration, cross-checked with the Made for You description"],
     "explicit", [ev("DOC005:T105", "So those 3 things are my most important features in spotify."),
                  ev("DOC005:T081", "So there is this one part of spotify called, made for you.", "context")])
cand("C010", "Keep ambient noise available, since Spotify would not be Spotify without it.",
     "must-have (\"without that I don't think spotify would be spotify\")", ["sometimes listens to ambient noise"],
     "explicit", [ev("DOC005:T105", "like sometimes I like to listen to ambient noise, so without that I don't think spotify would be spotify."),
                  ev("DOC005:T105", "Spotify has some really good ambient noises available.", "context")])
cand("C011", "Use the Made for You mixes (uniquely yours, day list, sound mind, repeat rewind, daily mixes) to get songs matched to the current vibe or to artists listened to a lot.",
     "likes and uses (\"I really like\")", ["one of these playlists is among the most used"],
     "explicit", [ev("DOC005:T081", "So there is this part of it called uniquely yours. where it would have a list."),
                  ev("DOC005:T081", "Apart from that, it creates like unique mixes every day like daily. Mix one to 6", "context")])
cand("C012", "Get a high proportion of liked songs in a playlist: about 10 to 12 out of 20 with Made for You, against about 3 out of 20 from manual search.",
     "preference with a stated rate", ["comparison with searching public playlists"],
     "explicit", [ev("DOC005:T085", "with this made for you, but by spotify, I would say the chances go up to around 10 to 12 songs out of 20.")])
cand("C013", "Set a sleep timer so music stops at the end of the song or after 25-30 minutes.",
     "likes (\"I like the sleep timer\")", ["Apple Music also has a sleep timer but with fewer options"],
     "explicit", [ev("DOC005:T065", "But Spotify has more options like Spotify has, you know, at the end of the song music stops playing, or 30"),
                  ev("DOC005:T065", "so I like the sleep timer that spotify has it.", "context")])
cand("C014", "Fall asleep with music playing and have it stop by itself.",
     "likes (\"And fall asleep. I like that.\")", [],
     "explicit", [ev("DOC005:T067", "And fall asleep. I I like that.")])
cand("C015", "If the streaming apps are unavailable, still have something playing in the background by playing a movie, Netflix, TV or the radio.",
     "hypothetical answer (\"I would still need something\")", ["interviewer posed the apps-unavailable scenario"],
     "explicit", [ev("DOC005:T079", "I would still need something. So I'm someone who doesn't really do well with silence in the background."),
                  ev("DOC005:T079", "But I always need something playing in the background.")])
cand("C016", "Have featured public playlists created by ordinary users, not only curators, that get the most traction, on the home screen.",
     "soft preference (\"it would be nice to maybe have\")", ["not primarily about the social aspect"],
     "explicit", [ev("DOC005:T093", "I think it would be nice to maybe have something on the home screen, like featured playlists."),
                  ev("DOC005:T093", "which are public playlists created by random people, not just by any curators that get the most traction.", "context")])
cand("C017", "That added home-screen feature would be cool.",
     "soft preference (\"would be cool\")", [],
     "explicit", [ev("DOC005:T095", "I think that would have that would be cool.")])
cand("C018", "Get playlist suggestions derived from other listeners who play the same songs, as a different perspective.",
     "proposal with uncertainty (\"maybe\", \"might be pretty cool\")", ["believes an algorithm cannot replicate human emotions"],
     "explicit", [ev("DOC005:T099", "if there is an algorithm on Spotify where. based on the playlist, I save, and I listen to if they find someone else listening to kind of the same songs. if they can suggest a playlist that they will listen to.")])
cand("C019", "Uncertainty about how well the similar-listener suggestion would work.",
     "uncertain (\"not sure how much it would work\")", [],
     "explicit", [ev("DOC005:T103", "So I think this way might be pretty cool. I'm not sure how much it would work, though.")])
cand("C020", "Be able to create a playlist that other people can view easily.",
     "positive evaluation (\"quite easy\")", ["people use Spotify much more than Apple Music"],
     "inferred", [ev("DOC005:T067", "So creating a playlist for people to view is quite easy.")])
cand("C021", "Listen to a wide range of genres, most often K-pop and R&B, alternating between the two.",
     "preference/background", ["also rock and grunge at times"],
     "explicit", [ev("DOC005:T019", "Lately, but most of the time it is more of, you know. k-pop! I like K-pop. I like R and B.")])
cand("C022", "Occasionally listen to podcasts (about 2% of the time).",
     "occasional", ["not really streaming songs"],
     "explicit", [ev("DOC005:T041", "Isn't streaming songs related. But again, very occasionally, I try to listen to podcasts."),
                  ev("DOC005:T043", "2% of the time. So it's very, very off.")])
cand("C023", "About once a year, when Spotify creates a playlist, go and check it out or add to it.",
     "unclear (\"maybe once a year\", \"don't really do that very often\")", ["transcript garbled around the object of the action"],
     "unknown", [ev("DOC005:T035", "when it creates a playlist, this happens like maybe once a year like, please go check my playlist, please go add it like it, or all of that, and then."),
                 ev("DOC005:T037", "I go and check out. I don't really do that very often.")])
cand("C024", "Use Spotify rather than Apple Music because of its social aspect and capabilities such as starting a jam and playlists.",
     "stated reason for switching", ["Apple Music felt limited for specific songs"],
     "explicit", [ev("DOC005:T047", "but I feel spotify is better for more of social aspect.")])
cand("C025", "Free-tier users complain about advertisements.",
     "reported third-party complaint", ["speaker has premium"],
     "explicit", [ev("DOC005:T089", "But then also aware that you know people with spotify free, complain about the advertisements.")])
cand("C026", "Be happy with the current Spotify subscription, which feels worth the price.",
     "satisfaction", ["has Spotify Premium"],
     "explicit", [ev("DOC005:T091", "That's true. But for me, I think I'm happy with what I have.")])
cand("C027", "Spotify covers the things Apple Music could not do.",
     "evaluation of current state", [],
     "explicit", [ev("DOC005:T063", "but I think Spotify actually covers that pretty well.")])
cand("C028", "An algorithm cannot really replicate human emotions.",
     "belief/limitation", ["said while proposing a similar-listener algorithm"],
     "explicit", [ev("DOC005:T101", "an algorithm cannot really replicate human emotions.")])
cand("C029", "The starter jam option is really cool.",
     "preference (\"really cool\")", ["mentioned together with shared playlists"],
     "explicit", [ev("DOC005:T067", "And then Scott also has the starter jam options, which I think is really cool, and the shared playlists over here.")])
cand("C030", "Listen to music almost all the time while awake (self-rated 4 of 5).",
     "state description", ["rating has been a 4 since age 13-14"],
     "explicit", [ev("DOC005:T007", "Music almost all the time, but not every moment. I'm awake."),
                  ev("DOC005:T009", "I think by nature, from the time I was around 13 or 14 it's been a 4, but.", "context")])
cand("C031", "Like the Discover new part of Spotify.",
     "preference (\"I really like\")", [],
     "explicit", [ev("DOC005:T083", "Discover new. I really like that part about spot, spotify.")])
cand("C032", "Play past favourite songs through the repeat rewind section.",
     "likes and uses", [],
     "explicit", [ev("DOC005:T081", "and then there's also this part of it called repeat rewind. where you can play past favorite songs.")])

goals = []


def goal(gid, stmt, ctx, origin, evidence, label, rationale, sp, assumption=None, steps=None, inf=None):
    j = {"label": label, "rationale": rationale, "supported_parts": sp,
         "unsupported_parts": [], "assumptions": assumption or [], "reasoning_steps": steps or []}
    goals.append({"candidate_id": gid, "statement": stmt, "actor": "Stakeholder",
                  "context": ctx, "origin": origin,
                  "inference": inf,
                  "evidence": evidence, "judgment": j})


goal("G001",
     "Keep music or other audio playing in the background at all times while awake, including during exam and peak-stress periods.",
     ["Frequency self-rated 4 of 5 and constant since age 13-14",
      "During exams or peak stress the rating may drop to 3 or 2, but background audio continues"],
     "explicit",
     [ev("DOC005:T011", "I still need to have something playing in the background at all."),
      ev("DOC005:T007", "Music almost all the time, but not every moment. I'm awake.", "context")],
     "direct",
     "原句直接表达'仍然需要在背景里一直有东西在放'，主体为受访者本人；T007 给出频率现状（醒来时几乎一直在听，但并非每一刻）。考试/高压期的评分下降条件按原句保留在 context，未把'4 分'写成固定要求。",
     ["持续背景声需求", "考试/高压期仍持续"])
goal("G002",
     "Use background music to distract from real-world stress and keep the sense that life is going on.",
     ["Reason given for needing music at this rate"],
     "explicit",
     [ev("DOC005:T013", "I think it kind of distracts me from the stress of the real world.")],
     "direct",
     "T013 明确说明音乐的作用是把自己从现实压力中分散出来，并让'生活还在继续、不是世界末日'。目标正文与这两层含义一致，未扩大为治疗或健康效果。",
     ["分散现实压力", "维持生活仍在进行的感觉"])
goal("G003",
     "Start a curated repeat playlist and let it play on shuffle and repeat until the playlist ends.",
     ["Typical routine, about 70% of usage",
      "Which playlist is chosen depends on what is needed at that moment"],
     "explicit",
     [ev("DOC005:T027", "I put it on shuffle. and then I put it on a repeat once the entire playlist is over.")],
     "direct",
     "T027 完整叙述步骤：打开 app、进入 playlist、想清楚当下需要什么、点开歌单、shuffle、整张放完后 repeat。按'操作+直接结果'保留为一个目标，shuffle/repeat 作为明确选定的播放方式写在正文，未拆成独立目标。",
     ["选歌单后以 shuffle 播放", "整张结束后 repeat"])
goal("G004",
     "Obtain specific mixes that Spotify does not have by using YouTube Music.",
     ["About 5% of listening"],
     "explicit",
     [ev("DOC005:T031", "Sometimes spotify don't have specific mixes that maybe I find on the Internet or something."),
      ev("DOC005:T031", "while around 5% is Youtube music.", "context")],
     "direct",
     "T031 说明 Spotify 缺少某些在别处找到的 mix，此时使用 YouTube Music，占比 5%。目标保留'对象=Spotify 没有的特定 mix、方式=YouTube Music'，未把 95% 的 Spotify 使用写成要求。",
     ["Spotify 缺少特定 mix 时的替代来源", "低频（约 5%）"])
goal("G005",
     "Search by the emotion I am feeling or by keywords to find a public playlist that matches exactly what I feel.",
     ["About 15% of usage"],
     "explicit",
     [ev("DOC005:T033", "I search for either the emotion that I'm feeling or keywords that I feel like someone might have already created a public playlist, too.")],
     "direct",
     "T033 明确描述：情绪化时用'正在感受的情绪'或关键词搜索，找别人已建好的公开歌单，以精确对上当下感受。目标保留'OR 两种检索依据'和'公开歌单'对象；转写中 15%/50% 比例不一致，未据以设定硬性比例。",
     ["按情绪或关键词检索（二者择一）", "目标是公开歌单"])
goal("G006",
     "Search with popular keywords across playlists and songs to find songs that match a vision I have in mind, listening through until inspiration strikes.",
     ["Used when dancing or shopping", "About 15% of usage"],
     "explicit",
     [ev("DOC005:T033", "and I want to find songs to match the vision I have in my mind."),
      ev("DOC005:T033", "I try to go through different playlists and songs via search with popular keywords"),
      ev("DOC005:T033", "and just listen through and see if inspiration strikes with any one of them.")],
     "direct",
     "原句给出情境（跳舞、购物时脑中有画面）、方式（popular keywords 搜索歌单与歌曲）、过程（逐首听过去直到有灵感），均保留；未把'购物/跳舞'写成通用场景。",
     ["以'脑中的画面'为目标匹配", "搜索后逐首试听"])
goal("G007",
     "Discover new songs by searching for a song heard outside the app and following similar-song suggestions, checking whether a better song can be found.",
     ["Discovery mostly starts with a small part heard online", "At times also while going through playlists"],
     "explicit",
     [ev("DOC005:T055", "I search for that particular song. I try to listen to it fully, and what spotify does is if I hit on next. it plays songs similar to that."),
      ev("DOC005:T083", "Discover new. I really like that part about spot, spotify.", "context")],
     "direct",
     "T055 描述来源（在别处听到一点）、动作（在 Spotify 搜该曲、完整听完、点 next 让系统续播相似歌曲）与评判（有没有更好的、是不是能找到的最好）。评估标准作为过程含义保留，未另造目标。",
     ["外部听到后回到 app 搜索", "借相似歌曲续播扩展"])
goal("G008",
     "Keep playlists available, as one of the features without which Spotify would not be complete.",
     ["Named first in the 3-4 indispensable features answer"],
     "explicit",
     [ev("DOC005:T105", "Definitely. Playlist is one made for use. Another."),
      ev("DOC005:T105", "So those 3 things are my most important features in spotify.", "context")],
     "direct",
     "T105 明确把 playlist 列为'没有它就不算 Spotify'的必备项之一（'Definitely. Playlist is one...'，同轮总结句'those 3 things are my most important features'）。转写 'made for use' 应为 Made for You 的识别噪声，不影响 playlist 属必备的判断。",
     ["playlist 属自述必备项"],
     ["'made for use' 视为 Made for You 的转写噪声，playlist 作为独立必备项的判断不依赖该片段"])
goal("G009",
     "Keep Made for You personalized recommendations available, as one of the features without which Spotify would not be complete.",
     ["The 'Another' item in the same enumeration"],
     "explicit",
     [ev("DOC005:T105", "So those 3 things are my most important features in spotify."),
      ev("DOC005:T081", "So there is this one part of spotify called, made for you.", "context")],
     "direct",
     "T105 的三项枚举里第二项转写不完整（'Another. Yeah. And I guess. Pub'），但'those 3 things'总结句与 T081 对 Made for You 的详细自述共同支持其属于三项必备之一；指代靠同轮上下文补足，未扩大内容。",
     ["Made for You 属三项必备之一"],
     ["转写缺失的第三项名称按 T081 的描述与 T105 的三项合计认定为 Made for You；若原答案为其他功能，本条需下调"])
goal("G010",
     "Keep ambient noise tracks available, as one of the features without which Spotify would not be complete.",
     ["Sometimes listens to ambient noise"],
     "explicit",
     [ev("DOC005:T105", "like sometimes I like to listen to ambient noise, so without that I don't think spotify would be spotify."),
      ev("DOC005:T105", "Spotify has some really good ambient noises available.", "context")],
     "direct",
     "原句直接说有时要听 ambient noise，'没有它 Spotify 就不像 Spotify'，并评价其质量好。强度（without...would not be）保留。",
     ["ambient noise 属自述必备项"])
goal("G011",
     "Use the Made for You mixes (uniquely yours, day list, sound mind, repeat rewind, daily mixes) to get songs matched to my current vibe or artists I listen to a lot.",
     ["One of these playlists is among the most used"],
     "explicit",
     [ev("DOC005:T081", "So there is this part of it called uniquely yours. where it would have a list."),
      ev("DOC005:T081", "Apart from that, it creates like unique mixes every day like daily. Mix one to 6", "context")],
     "direct",
     "T081 逐项列举 uniquely yours（day list、sound mind）、repeat rewind、每日 daily mix 1-6、按常听艺人生成的相似风格 mix，并说自己真的在用（其中一个是常用歌单）。列举作为同一功能的构成保留在正文，未拆成多个目标。",
     ["按当下 vibe 或常听艺人取歌", "包含日更 mix 与回顾歌单"])
goal("G012",
     "Get playlists where most songs are ones I like - around 10 to 12 out of 20 with Made for You, against about 3 out of 20 from manual search.",
     ["Comparison with manually found public playlists"],
     "explicit",
     [ev("DOC005:T085", "with this made for you, but by spotify, I would say the chances go up to around 10 to 12 songs out of 20.")],
     "direct",
     "原句给出两个可核对的数量：手动找到的歌单约 3/20 喜欢，Made for You 约 10-12/20。数量与比较条件均保留，未把它上升为对所有歌单的硬指标。",
     ["数量区间 10-12/20", "对照 3/20 的手动搜索"])
goal("G013",
     "Set a sleep timer so music stops automatically at the end of the song or after 25-30 minutes when falling asleep.",
     ["Apple Music also has a sleep timer, with fewer options"],
     "explicit",
     [ev("DOC005:T065", "at the end of the song music stops playing"),
      ev("DOC005:T067", "And fall asleep. I I like that.", "context")],
     "direct",
     "T065 说明喜欢 sleep timer，并列出选项（一首结束即停、25 或 30 分钟），T067 紧接着说'然后睡着，我喜欢这样'，即目的为入睡时自动停止播放。选项与目的均保留；未编造默认时长。",
     ["可选停止条件（曲末/25/30 分钟）", "目的为入睡时停播"])
goal("G014",
     "Keep something playing in the background even when the streaming apps are unavailable, by playing a movie, Netflix, TV, or the radio.",
     ["Hypothetical scenario put by the interviewer; the answer states the need would remain"],
     "explicit",
     [ev("DOC005:T079", "I would still need something. So I'm someone who doesn't really do well with silence in the background."),
      ev("DOC005:T079", "But I always need something playing in the background.")],
     "direct",
     "在'所有 app 都不可用'的假设情境下，受访者明确说自己仍然需要背景声、不习惯背景里的安静，并给出降级手段（电影/Netflix/电视/收音机），最后重申'always need something playing'。情境条件与选定手段保留；手段的先后为叙述顺序，未写成必须同时采用。",
     ["情境：流媒体 app 不可用", "降级手段：电影/Netflix/TV/收音机"],
     ["把假设情境下'我会怎么做'的回答视为其真实偏好；原文未在真实缺 app 时验证"])
goal("G015",
     "See featured public playlists created by ordinary users (not only curators) with the most traction on the home screen.",
     ["Soft preference: 'would be nice', 'would be cool'", "Not primarily about the social aspect, but it does encompass it"],
     "explicit",
     [ev("DOC005:T093", "I think it would be nice to maybe have something on the home screen, like featured playlists."),
      ev("DOC005:T093", "which are public playlists created by random people, not just by any curators that get the most traction.", "context")],
     "direct",
     "T093 明确提出希望首页有 featured playlists，限定为普通用户而非策展人创建、最有热度的公开歌单；T095 'would be cool' 与 T097 '不是主要动机但确实涉及' 均属弱强度，已作为偏好强度保留，未升级为必须。",
     ["位置：首页", "来源：普通用户而非策展人", "排序依据：热度最高"],
     None)
goal("G016",
     "Get playlist suggestions derived from other listeners who play the same songs, as a different perspective.",
     ["Hedged: 'maybe', 'might be pretty cool', 'not sure how much it would work'",
      "Speaker believes an algorithm cannot replicate human emotions"],
     "explicit",
     [ev("DOC005:T099", "if there is an algorithm on Spotify where. based on the playlist, I save, and I listen to if they find someone else listening to kind of the same songs. if they can suggest a playlist that they will listen to."),
      ev("DOC005:T103", "So I think this way might be pretty cool. I'm not sure how much it would work, though.", "context")],
     "direct",
     "T099 提出基于自己歌单与收听、找到听同类歌曲的其他用户、再推荐他们听的歌单；T097 说明动机是'另一种视角'；T103 明确不确定可行程度。提议强度与不确定均保留，未写成承诺或已采纳方案。",
     ["依据：自己保存/收听的歌单", "线索：听同样歌曲的其他用户", "动机：不同视角"],
     None)
goal("G017",
     "Keep being able to create and share playlists that other people can view easily.",
     ["Inferred from the stated reason for switching to Spotify (social aspect)"],
     "inferred",
     [ev("DOC005:T067", "So creating a playlist for people to view is quite easy."),
      ev("DOC005:T047", "but I feel spotify is better for more of social aspect.", "context")],
     "inferred",
     "T067 陈述'给别人看的歌单建起来很容易'是现状评价，不是明确要求；但 T047 把 social aspect 列为从 Apple Music 换到 Spotify 的理由，说明可分享性是其在意的能力。据此推断其希望维持该能力，属维持性偏好而非硬性需求。",
     ["换用理由含 social aspect", "共享歌单是其中一项具体能力"],
     ["把'换用理由中的社会性'与'共享歌单容易'合并理解为对可分享性的维护意愿；原文未直接说'必须保留'"],
     ["T047 换用理由 → social aspect 是其看重的维度", "T067 把 social aspect 具体化为'给别人看的歌单容易建'", "推断：希望继续保有该能力"],
     {"basis_candidate_ids": ["G017"],
      "reason": "T067 与 T047 均附着于本目标自身，推断依据为同一目标的原文陈述而非其他目标，故 basis 指向本目标 ID。",
      "assumptions": ["受访者换用理由中的偏好会转化为维持意愿"]})

# ---------- ledger ----------
entries = []


def ent(cid, disp, gids, reason):
    entries.append({"candidate_id": cid, "disposition": disp,
                    "final_goal_ids": gids, "reason": reason})


ent("C001", "keep", ["G001"], "原句直接表达持续背景声需求，整理为 G001，保留考试/高压期条件。")
ent("C002", "keep", ["G002"], "原句即'分散现实压力、生活仍在继续'的目的陈述，单独成目标 G002，未与手段合并。")
ent("C003", "keep", ["G003"], "步骤与播放方式合成一个'开始并循环播放歌单'的目标，shuffle/repeat 作为选定方式保留。")
ent("C004", "keep", ["G004"], "对象（Spotify 没有的特定 mix）与方式（YouTube Music）明确，保留 5% 低频强度。")
ent("C005", "keep", ["G005"], "按情绪/关键词找公开歌单是独立动作与结果，成 G005。")
ent("C006", "keep", ["G006"], "'按脑中画面找歌并逐首试听'与情绪检索的检索依据、目的不同，另立 G006。")
ent("C007", "keep", ["G007"], "外部听到→站内搜索→相似续播→比较是否更好，属同一发现流程，成 G007。")
ent("C008", "keep", ["G008"], "playlist 在 T105 被明确列为必备项，作为功能可用性目标保留。")
ent("C009", "keep", ["G009"], "枚举中第二项指代不完整，但由同轮总结句与 T081 交叉确认为 Made for You，成 G009。")
ent("C010", "keep", ["G010"], "ambient noise 为三项必备之一，单独成 G010。")
ent("C011", "keep", ["G011"], "Made for You 的具体用法（day list、repeat rewind、daily mix 等）成 G011，与'必备可用'的 G009 区分。")
ent("C012", "keep", ["G012"], "喜欢比例 10-12/20 与对照 3/20 是可核对的数量结果，成 G012。")
ent("C013", "keep", ["G013"], "sleep timer 的选项与目的明确，成 G013。")
ent("C014", "merge", ["G013"], "'And fall asleep. I like that' 说明 sleep timer 的目的，与 C013 同一意图，并入 G013。")
ent("C015", "keep", ["G014"], "假设情境下仍要背景声并给出降级手段，作为 G001 的情境化目标单独保留为 G014。")
ent("C016", "keep", ["G015"], "首页 featured 公开歌单的提议明确，成 G015（弱强度）。")
ent("C017", "merge", ["G015"], "'would be cool' 只是同一提议的强度补充，并入 G015。")
ent("C018", "keep", ["G016"], "同类听众歌单推荐是独立提议，成 G016，保留不确定语气。")
ent("C019", "merge", ["G016"], "'not sure how much it would work' 是该提议的不确定性限定，并入 G016 的 context。")
ent("C020", "keep", ["G017"], "共享歌单现状评价，结合 T047 换用理由推断为维持性偏好，成 G017（inferred）。")
ent("C021", "exclude", [], "仅陈述常听曲风（K-pop/R&B 及较广范围），属口味背景，未表达要达到或维持的结果；不据偏好造需求。")
ent("C022", "exclude", [], "播客是 2% 的低频使用事实，且受访者自己说与 streaming songs 关系不大，无期望结果。")
ent("C023", "uncertain", [], "转写在此处严重残缺（对象与动作不明，'please go check my playlist, please go add it'），无法确定所指功能与意图；按不确定保留，不建目标。")
ent("C024", "merge", ["G017"], "换用 Spotify 的社会性理由，是 G017 推断的依据之一，并入 G017。")
ent("C025", "exclude", [], "广告抱怨来自免费用户的他人转述，受访者为 premium 且未表达自身避广告目标，不作本人目标。")
ent("C026", "exclude", [], "'很满意、物有所值'是对现状的评价，未提出改善或维持要求；不把满意度改写成订阅维持目标。")
ent("C027", "exclude", [], "对'Spotify 已覆盖 Apple Music 做不到的事'的现状评价，无未满足需求，不造目标。")
ent("C028", "exclude", [], "属对算法能力的信念/限制，不是期望结果；作为 G016 的假设背景保留，不单列目标。")
ent("C029", "exclude", [], "jam 只说'really cool'，未说明要达成什么结果，属纯偏好；不为偏好造目标。")
ent("C030", "exclude", [], "自评 4 分与'almost all the time'是现状描述，非意图；作为 G001 的频率证据（context）使用。")
ent("C031", "merge", ["G007"], "'喜欢 Discover new'与 G007 的发现新歌同一意图，仅强化偏好，并入 G007。")
ent("C032", "merge", ["G011"], "repeat rewind 是 Made for You 的组成部分，与 G011 同一对象的限定，不另立目标。")

source_checks = [
    {"check_id": "S1", "evidence_candidates": [ev("DOC005:T011", "I still need to have something playing in the background at all.")],
     "candidate_ids": ["C001"], "final_goal_ids": ["G001"], "outcome": "represented",
     "reason": "回查确认'still need...at all'是持续需求而非一次性偏好，且与考试/高压期条件同句，G001 已承接。"},
    {"check_id": "S2", "evidence_candidates": [ev("DOC005:T013", "I think it kind of distracts me from the stress of the real world.")],
     "candidate_ids": ["C002"], "final_goal_ids": ["G002"], "outcome": "represented",
     "reason": "该句是回答'为什么需要以这个频率听音乐'，属目的陈述；G002 保留其分散压力与生活继续两层含义。"},
    {"check_id": "S3", "evidence_candidates": [ev("DOC005:T033", "I search for either the emotion that I'm feeling or keywords that I feel like someone might have already created a public playlist, too."),
                                               ev("DOC005:T033", "if I have something in mind. and I want to find songs to match the vision I have in my mind. I try to go through different playlists and songs via search with popular keywords, and then I find them, and just listen through and see if inspiration strikes with any one of them.")],
     "candidate_ids": ["C005", "C006"], "final_goal_ids": ["G005", "G006"], "outcome": "represented",
     "reason": "T033 一段内含两种检索依据与两种目的（对上情绪 / 对上脑中的画面），拆为 G005、G006 并各自保留方式；比例自述 15%/15%/50% 矛盾，未写死。"},
    {"check_id": "S4", "evidence_candidates": [ev("DOC005:T105", "So those 3 things are my most important features in spotify."),
                                               ev("DOC005:T105", "Definitely. Playlist is one made for use. Another.")],
     "candidate_ids": ["C008", "C009", "C010"], "final_goal_ids": ["G008", "G009", "G010"], "outcome": "represented",
     "reason": "T105 是回答'没有它就不完整的 3-4 项'，三项分别成 G008/G009/G010；三项合一的组判断见 decisions.questions（未建组，理由已记）。"},
    {"check_id": "S5", "evidence_candidates": [ev("DOC005:T079", "I would still need something. So I'm someone who doesn't really do well with silence in the background.")],
     "candidate_ids": ["C015"], "final_goal_ids": ["G014"], "outcome": "represented",
     "reason": "回查上下文确认这是 T072-T078 铺垫的假设情境（app 不可用、YouTube 也排除），G014 保留情境条件，未当成日常事实。"},
    {"check_id": "S6", "evidence_candidates": [ev("DOC005:T035", "when it creates a playlist, this happens like maybe once a year like, please go check my playlist, please go add it like it, or all of that, and then.")],
     "candidate_ids": ["C023"], "final_goal_ids": [], "outcome": "uncertain",
     "reason": "转写残缺，'please go check my playlist'的主体与对象都不可确定（Spotify 生成？他人？），无法判断意图，保留待确认。"},
    {"check_id": "S7", "evidence_candidates": [ev("DOC005:T089", "But then also aware that you know people with spotify free, complain about the advertisements."),
                                               ev("DOC005:T091", "That's true. But for me, I think I'm happy with what I have.")],
     "candidate_ids": ["C025", "C026"], "final_goal_ids": [], "outcome": "excluded",
     "reason": "广告抱怨明确是他人（免费用户）的情况，本人表示满意；两条都不构成本人意图，排除并说明，避免把满意度写成维持要求。"},
    {"check_id": "S8", "evidence_candidates": [ev("DOC005:T101", "an algorithm cannot really replicate human emotions.")],
     "candidate_ids": ["C028"], "final_goal_ids": [], "outcome": "excluded",
     "reason": "信念陈述，不构成目标；作为 G016 的假设背景保留，未把信念当事实。"},
    {"check_id": "S9", "evidence_candidates": [ev("DOC005:T047", "but I feel spotify is better for more of social aspect."),
                                               ev("DOC005:T067", "So creating a playlist for people to view is quite easy.")],
     "candidate_ids": ["C020", "C024"], "final_goal_ids": ["G017"], "outcome": "represented",
     "reason": "两处均为现状/理由陈述，不作 direct；按推断规则合成 G017 并标 inferred，假设写在 inference 中。"},
    {"check_id": "S10", "evidence_candidates": [ev("DOC005:T007", "Music almost all the time, but not every moment. I'm awake.")],
     "candidate_ids": ["C030"], "final_goal_ids": [], "outcome": "excluded",
     "reason": "自评频率是现状描述，不升级为独立目标；仅作为 G001 的频率 context 证据。"},
    {"check_id": "S11", "evidence_candidates": [ev("DOC005:T053", "I don't think so most of the time."),
                                                ev("DOC005:T055", "I search for that particular song. I try to listen to it fully, and what spotify does is if I hit on next. it plays songs similar to that.")],
     "candidate_ids": ["C007"], "final_goal_ids": ["G007"], "outcome": "represented",
     "reason": "T053 否认'只有 15% 时段才发现新歌'，T055 给出实际流程；G007 未把发现限定在情绪检索时段，条件无误扩散。"},
    {"check_id": "S12", "evidence_candidates": [ev("DOC005:T065", "at the end of the song music stops playing"),
                                                ev("DOC005:T067", "And fall asleep. I I like that.")],
     "candidate_ids": ["C013", "C014"], "final_goal_ids": ["G013"], "outcome": "represented",
     "reason": "选项与目的分处两轮，合并为一个 sleep timer 目标；未把 Apple Music 的比较写成要求。"},
]

passes = [{
    "pass_id": "P1", "kind": "initial", "context": "isolated", "status": "completed",
    "window_results": [{"window_id": w["window_id"], "status": "processed", "reason": ""} for w in wins]
}]

full_ctx = {
    "status": "completed",
    "reason": "先通读 116 轮全文，再按 4/2 的 57 个窗口逐窗处理，最后回看全篇：核对指代（'this way' 指 T099 的相似听众推荐、'those 3 things' 指 T105 三项、'that' 指 sleep timer、'made for use' 指 Made for You、'the other 50%' 疑为 15% 的口误）、问答应答范围（T052-T057 澄清发现新歌不限于情绪检索；T060-T063 确认无未满足操作）、条件继承（考试/高压期 T011；app 不可用的假设 T072-T079；免费用户广告抱怨 T089 非本人）、例外（T031 YouTube Music 5%；T041 播客 2%；T035 一年一次）、相反/相反证据（T063 现状被覆盖、T089-T091 满意、T101 算法不能复制情绪）。"
}

limitations = [
    "源为英文访谈转写，ASR 噪声较多（如 'made for use' 应为 Made for You、'Scott' 应为 Spotify、'I would be a fool' 应为 4 分），关键判断已用同轮/邻轮互证，但个别指代仍不完整（T105 三项枚举中的第二项、T035 的对象）。",
    "T033 中受访者自述比例前后不一致（15%/15% 之后又称 'the other 50%'），未据以设定精确百分比目标。",
    "T014-T079 的 app 不可用情境是访谈者假设，受访者的回答未被真实情境验证；G014 的假设已写入 assumptions。",
    "未获得音频时间戳，speaker 仅按转写标注（Interviewer/Stakeholder），无法独立核验说话人身份。",
]

# ---------- decisions ----------
relations = [
    {"relation_id": "R1", "source_id": "G003", "target_id": "G001", "type": "operationalization",
     "status": "supported", "conditions": ["when choosing music for routine listening (about 70% of usage)"],
     "assumptions": [],
     "rationale": "T027 描述的'打开歌单→shuffle→整张 repeat'是受访者维持'背景一直有音乐'的主要做法（自述约 70% 使用），属实现方式→目的；方式不保证在所有情境下唯一。",
     "evidence_ids": [],
     "evidence_quotes": [{"source_id": "DOC005:T027", "quote": "I have the playlist that I listen to the most which are usually my repeat playlist, which is the list of all the songs I usually listen to on the repeat.", "role": "basis"}]},
    {"relation_id": "R2", "source_id": "G014", "target_id": "G001", "type": "specialization",
     "status": "supported", "conditions": ["streaming apps (including YouTube) unavailable"],
     "assumptions": ["假设情境下的回答反映真实偏好"],
     "rationale": "G014 是 G001 在'app 不可用'这一更具体情境下的目标（改用电影/Netflix/电视/收音机），情境更窄、结果同为'一直有背景声'，符合具体情境→一般目标。",
     "evidence_ids": [],
     "evidence_quotes": [{"source_id": "DOC005:T079", "quote": "I would still need something. So I'm someone who doesn't really do well with silence in the background.", "role": "basis"}]},
    {"relation_id": "R3", "source_id": "G011", "target_id": "G012", "type": "operationalization",
     "status": "supported", "conditions": ["when judging how many songs in a playlist are liked"],
     "assumptions": [],
     "rationale": "T085 直接比较：手动搜到的歌单约 3/20 喜欢，而 Made for You 把比例提到 10-12/20。用 Made for You 取歌是达成'高命中率歌单'的方式，故为实现方式→目的。",
     "evidence_ids": [],
     "evidence_quotes": [{"source_id": "DOC005:T085", "quote": "with this made for you, but by spotify, I would say the chances go up to around 10 to 12 songs out of 20.", "role": "basis"}]},
    {"relation_id": "R4", "source_id": "G001", "target_id": "G002", "type": "operationalization",
     "status": "supported", "conditions": [],
     "assumptions": [],
     "rationale": "T013 是回答'为什么需要以这个频率听'：让背景一直有音乐（G001）是他获得'从现实压力中分散、生活仍在继续'（G002）的方式，属方式→目的，方向不能反写。",
     "evidence_ids": [],
     "evidence_quotes": [{"source_id": "DOC005:T013", "quote": "I think it kind of distracts me from the stress of the real world.", "role": "basis"}]},
    {"relation_id": "R5", "source_id": "G005", "target_id": "G002", "type": "contribution",
     "status": "proposed", "conditions": ["when feeling a particular way"],
     "assumptions": ["按当下情绪选歌有助于情绪调节，而情绪调节属缓解现实压力的一部分"],
     "rationale": "T033 说情绪上来时要用'正好对上感受'的歌单，这有助于情绪处理；但受访者没把该行为直接连到'缓解现实压力'，帮助关系属推断，标 proposed。",
     "evidence_ids": [],
     "evidence_quotes": [{"source_id": "DOC005:T033", "quote": "And then I need some songs to find exactly what I'm feeling.", "role": "basis"}]},
    {"relation_id": "R6", "source_id": "G016", "target_id": "G007", "type": "contribution",
     "status": "proposed", "conditions": ["if such a similar-listener algorithm existed"],
     "assumptions": ["他人歌单可提供自己未听过的新歌"],
     "rationale": "T099 想让系统按'听同样歌曲的人'推荐歌单，可能帮助发现新歌；但受访者把动机说成'另一种视角'，且自陈不确定可行性，故只记 proposed，不主张充分。",
     "evidence_ids": [],
     "evidence_quotes": [{"source_id": "DOC005:T099", "quote": "if they can suggest a playlist that they will listen to.", "role": "basis"}]},
]

questions = [
    {"target_type": "model", "target_id": "DOC005-goal-model",
     "message": "精化组为空：已按 T105（三项必备：playlist / Made for You / ambient noise）检查过 AND 候选，但受访者只声明'缺一不可'，未声明三项齐备即足以使 Spotify 完备；且 T031 的 YouTube Music 5%、T065-T067 的 sleep timer、T067 的 shared playlists 显示三项之外仍有被看重的需求，异常场景存在缺口，因此未建 supported 组。若您认为应按'缺一不可'建必要性组，请指示。"},
    {"target_type": "model", "target_id": "DOC005-goal-model",
     "message": "已检查 T079 的电影/Netflix/电视/收音机降级链：四者是同一父目标（持续背景声）的替代手段，任一时段只适用其一，属 OR 而非 AND；且材料未给出各分支的完整满足依据，故未建组。是否需要以'方案 N'形式单独呈现这些替代？"},
    {"target_type": "model", "target_id": "DOC005-goal-model",
     "message": "已检查其余 AND 精化候选并逐条判为无依据：(1) G015/G016 与 G007（发现新歌）只有'另一种视角/可能有用'的帮助表述，材料未声称二者共同足以找到新歌；(2) G003 与 G014 是 G001 在不同情境下的两种手段，属替代而非共同满足；(3) G013（sleep timer）与 G010（ambient noise）虽都涉及播放，但对象与目的不同，共同父目标只能由分析者补写，故不建组；(4) G008/G009/G010 的必要性见上条 model 问题。上述判断均保留为待确认，不视为已排除。"},
    {"target_type": "goal", "target_id": "G017",
     "message": "G017 由 T047 的换用理由与 T067 的'共享歌单很容易'推断而来（inferred）。原文没有'必须保留可分享能力'的表述，是否应降为偏好背景而不作目标？"},
    {"target_type": "goal", "target_id": "G014",
     "message": "G014 来自访谈者假设情境（app 全不可用）的回答，已按假设保留。是否应将'电影/Netflix/电视/收音机'的先后顺序视为优先级，而非并列手段？"},
    {"target_type": "goal", "target_id": "G004",
     "message": "G004 依据 5% 的 YouTube Music 使用事实（Spotify 缺少特定 mix 时）。这是行为事实还是应作为'获取缺失 mix'的目标保留？"},
    {"target_type": "goal", "target_id": "G016",
     "message": "G016 是带'not sure how much it would work'的提议，是否应保留为目标，或仅作为改进建议记录？"},
]

spec = {
    "document_id": "DOC005",
    "raw_candidates": raw,
    "goals": goals,
    "review_questions": [
        {"candidate_ids": ["G008", "G009", "G010"],
         "question": "T105 的三项必备特性是否构成一个 AND 精化组（共同满足'Spotify 完备'）？",
         "reason": "受访者只给出必要性（缺一不可），未给出充分性；且三项之外仍有被看重的功能，故未建组，留待确认。"},
        {"candidate_ids": ["G016", "G017"],
         "question": "两处弱强度/推断型目标（相似听众推荐、共享歌单能力）是否应保留？",
         "reason": "前者自陈不确定可行性，后者由换用理由推断，均未直接说'必须'。"},
    ],
    "limitations": limitations,
    "ledger": {
        "model": "deepseek-v4.1-flash",
        "temperature": "unknown",
        "budget": "1 initial pass + <=2 repair rounds",
        "usage": "unknown",
        "skill_revision": "a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
        "prompt_revision": "task-prompt-v1",
        "planned_passes": 1,
        "stop_reason": "完成一次整篇读取与 57 窗逐窗处理、全篇校正后，未再发现新的有据意图；对 T105 组与 T035 残句等缺口无新证据可解，按限制记录并停止。",
        "passes": passes,
        "full_context_review": full_ctx,
        "entries": entries,
        "source_checks": source_checks,
    },
    "decisions": {
        "relations": relations,
        "groups": [],
        "questions": questions,
        "reassessments": [],
    },
}

out = ROOT / "spec.json"
out.write_text(json.dumps(spec, ensure_ascii=False, indent=2, allow_nan=False) + "\n", encoding="utf-8")
print("goals", len(goals), "candidates", len(raw), "entries", len(entries),
      "relations", len(relations), "windows", len(passes[0]["window_results"]))
print("wrote", out)
