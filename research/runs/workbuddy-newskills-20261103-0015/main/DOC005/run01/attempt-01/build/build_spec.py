import json, os

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open(os.path.join(BASE, 'source/DOC005.json'), encoding='utf-8'))
turns = {t['source_id']: t['text'] for t in src['turns']}
win = json.load(open(os.path.join(BASE, 'build/source-windows.json'), encoding='utf-8'))
wins = win['windows']
cands = json.load(open(os.path.join(BASE, 'build/raw-candidates-built.json'), encoding='utf-8'))
CIDX = {c['candidate_id']: c for c in cands}

def ev(sid, q, role='basis'):
    assert turns[sid].count(q) == 1, (sid, q)
    return {'source_id': sid, 'quote': q, 'role': role}

def E(*pairs):
    return [ev(*p) for p in pairs]

S = 'Stakeholder'
goals = []

def G(gid, statement, context, evidence, label, rationale, origin='explicit', inference=None):
    goals.append({'candidate_id': gid, 'statement': statement, 'actor': S,
                  'context': context, 'origin': origin, 'inference': inference,
                  'evidence': evidence,
                  'judgment': {'label': label, 'rationale': rationale,
                               'supported_parts': [], 'unsupported_parts': [],
                               'assumptions': [], 'reasoning_steps': []}})

G('G001',
  'Keep audio playing in the background almost all the time while awake, still needing something playing during exam or peak-stress periods, and fall back to a movie, TV or radio when the streaming apps are unavailable.',
  ['Listening is described as continuous background audio rather than attentive listening'],
  E(('DOC005:T007', "Music almost all the time, but not every moment. I'm awake."),
    ('DOC005:T011', "I still need to have something playing in the background at all."),
    ('DOC005:T079', "But I always need something playing in the background."),
    ('DOC005:T079', "So I'm someone who doesn't really do well with silence in the background.")),
  'direct',
  '三处原句分别给出“清醒时几乎全程播放”、压力期“仍需要背景声”和“总是需要背景声、不适于静音”，主体、状态与兜底条件一致；兜底媒介（电影/电视/广播）是受访者自己给出的替代方式，非分析者添加。')

G('G002',
  'Use music in the background to be distracted from the stress of the real world and to keep the sense that life is happening rather than it being the end of the world.',
  [],
  E(('DOC005:T013', 'I think it kind of distracts me from the stress of the real world.'),
    ('DOC005:T013', "My life is happening. It's not the end of the world.")),
  'direct',
  '受访者直接回答“为什么需要听音乐”，把背景音乐与“分散现实压力”“感到生活仍在继续”相连，未见相反表述。')

G('G003',
  'Play a saved repeat playlist: open the app, go to the playlist section, pick the playlist for the current need, put it on shuffle and repeat once the whole playlist ends.',
  ['Playlists are one of the features without which the service would not be complete'],
  E(('DOC005:T027', "so it's basically open the app go to the playlist section."),
    ('DOC005:T027', 'I put it on shuffle. and then I put it on a repeat once the entire playlist is over.'),
    ('DOC005:T105', 'Definitely. Playlist is one')),
  'direct',
  '操作顺序、对象（已保存的 repeat playlist）和明确选定的方式（shuffle + 整单循环）均出自原句；T105 只补充“歌单不可或缺”的强度，未改变动作。')

G('G004',
  'When feeling a particular emotion, search by that emotion or by keywords for a public playlist and play it to match the feeling exactly.',
  ['About 15% of usage'],
  E(('DOC005:T033', "when I'm feeling a particular way. And then I need some songs to find exactly what I'm feeling."),
    ('DOC005:T033', "I search for either the emotion that I'm feeling or keywords that I feel like someone might have already created a public playlist, too.")),
  'direct',
  '检索方式（按情绪或关键词、找他人已建的公开歌单）与目的（精确匹配当下情绪）均为原文明述，未泛化为一般推荐。')

G('G005',
  'Find songs that match a vision in mind, for dance or shopping, by searching popular keywords across playlists and listening through until inspiration strikes.',
  ['Stakeholder is a dancer and enjoys shopping'],
  E(('DOC005:T033', 'I want to find songs to match the vision I have in my mind. I try to go through different playlists and songs via search with popular keywords, and then I find them, and just listen through and see if inspiration strikes with any one of them.')),
  'direct',
  '原句给出触发情境（心里已有画面，用于舞蹈或购物）、检索方式（热门关键词浏览多个歌单）与验收（试听后灵感出现），逐项对应。')

G('G006',
  'Discover new songs by searching a song heard elsewhere, listening to it fully, then exploring the similar songs Spotify plays next and judging whether any is better or worse and whether it is the best available.',
  ['Also happens while listening to the usual playlist'],
  E(('DOC005:T055', 'I search for that particular song. I try to listen to it fully, and what spotify does is if I hit on next. it plays songs similar to that.'),
    ('DOC005:T055', 'Do I like anyone better, or do I like anything worse. But is this the best I can find?'),
    ('DOC005:T057', 'Yeah, that is accurate.')),
  'direct',
  '发现路径（外部听到片段→站内搜索→完整试听→下一首相似推荐→比较优劣与是否最优）按原序保留；T057 明确确认“听歌单时也会想听新歌”。')

G('G007',
  'Fall asleep with the sleep timer set so that playback stops at the end of the song or after a chosen interval such as 25 or 30 minutes.',
  ['Used to fall asleep'],
  E(('DOC005:T065', 'I like the sleep timer that spotify has it.'),
    ('DOC005:T065', 'at the end of the song music stops playing, or 30'),
    ('DOC005:T067', 'And fall asleep. I I like that.')),
  'direct',
  '定时停止的具体选项（曲末、30 分钟、25 分钟）与使用目的（入睡）均为原文明述；转写中“30Â min”为编码异常，只引用可核验片段。')

G('G008',
  'Create playlists that other people can view.',
  ['People use Spotify much more than Apple Music'],
  E(('DOC005:T067', 'So creating a playlist for people to view is quite easy.')),
  'direct',
  '原句把“创建他人可查看的歌单”作为使用中的实际能力与优点陈述，本目标按此保留；强度上只是被称赞的现状能力，未表达为强制要求（见问题 Q2）。')

G('G009',
  'Start a Jam session so that other people can listen along.',
  ['Described as part of the social aspect that motivated the switch to Spotify'],
  E(('DOC005:T047', 'Spotify has quite a few capabilities, like, you know, starting a jam.'),
    ('DOC005:T067', 'Scott also has the starter jam options, which I think is really cool')),
  'direct',
  'Jam 会话被明确点名为喜欢的社交能力（“really cool”），故保留为偏好强度目标；原文未说明实际使用频率，也未称其为必需。')

G('G010',
  'Use "Made for you" personalized mixes (day list, sound mind, repeat rewind, daily mixes) that surface loved songs, with a hit rate of about 10 to 12 of 20 rather than 3 of 20 from searched playlists.',
  ['"Made for you" is one of the three features without which the service would not be complete'],
  E(('DOC005:T081', 'So there is this part of it called uniquely yours. where it would have a list.'),
    ('DOC005:T081', 'it creates like unique mixes every day like daily.'),
    ('DOC005:T085', 'with this made for you, but by spotify, I would say the chances go up to around 10 to 12 songs out of 20.'),
    ('DOC005:T105', 'So those 3 things are my most important features in spotify.')),
  'direct',
  '功能构成（day list、sound mind、repeat rewind、每日 mix）见 T081，质量口径（10–12/20 对比 3/20）见 T085，不可或缺性见 T105；“around”保留为约数，未固化为硬阈值。')

G('G011',
  'Have ambient noise tracks available as one of the features without which the service would not be complete.',
  ['Ambient noise is one of the three features without which the service would not be complete'],
  E(('DOC005:T105', "sometimes I like to listen to ambient noise, so without that I don't think spotify would be spotify."),
    ('DOC005:T105', 'Spotify has some really good ambient noises available.')),
  'direct',
  '原句明示“有时喜欢听环境音”并以“没有它 Spotify 就不是 Spotify”表达不可或缺，强度与对象均保留。')

G('G012',
  'See featured public playlists on the home screen: playlists created by random people rather than only curators, and those getting the most traction.',
  [],
  E(('DOC005:T093', 'I think it would be nice to maybe have something on the home screen, like featured playlists. which are public playlists created by random people, not just by any curators that get the most traction.'),
    ('DOC005:T095', 'I think that would have that would be cool.')),
  'direct',
  '“would be nice / would be cool”的建议强度按原文保留，未升级为承诺；位置（首页）、来源（普通用户而非策展人）、排序（热度最高）均在句中。')

G('G013',
  'Would like an algorithm on Spotify that, based on the playlists saved and listened to, suggests playlists from other people listening to the same songs, as a different perspective.',
  ['Stakeholder is not sure how much it would work'],
  E(('DOC005:T099', 'maybe if there is an algorithm on Spotify where. based on the playlist, I save, and I listen to if they find someone else listening to kind of the same songs. if they can suggest a playlist that they will listen to.'),
    ('DOC005:T103', "So I think this way might be pretty cool. I'm not sure how much it would work, though.")),
  'direct',
  '机制（按已保存/在听歌单匹配相似听众→推荐其歌单）与目的（换个视角）为原文明述；受访者本人对效果的不确定写入 context 与问题，不作为支持缺口。')

G('G014',
  'Access specific mixes that Spotify does not have, using YouTube Music for that roughly 5% of listening.',
  ['About 5% of listening currently happens on YouTube Music'],
  E(('DOC005:T031', "Sometimes spotify don't have specific mixes that maybe I find on the Internet or something."),
    ('DOC005:T031', 'around 95% is spotify. while around 5% is Youtube music.')),
  'inferred',
  '原文只陈述现状（约 5% 改用 YouTube Music 听 Spotify 没有的 mix），未直接说“希望获得这些 mix”；由跨应用行为推断存在取得缺失 mix 的意图，主体、对象与比例均保留。',
  origin='inferred',
  inference={'basis_candidate_ids': ['G001'],
             'reason': '受访者持续需要背景音乐（G001），并明确说明当 Spotify 缺少某些 mix 时改用 YouTube Music，据此推断其需要取得这些缺失的 mix。',
             'assumptions': ['这 5% 的跨应用使用反映对特定 mix 的稳定需求，而非一次性偶然行为']})

# ---- 覆盖记录 ----
entries = [
 ('C001', 'keep', ['G001'], '原句即“清醒时几乎全程播放”，作为 G001 主候选保留。'),
 ('C002', 'merge', ['G001'], '与 C001 同一状态（持续背景声），只是补充考试/高压期仍需播放的条件，合并后条件保留在 G001 正文。'),
 ('C003', 'keep', ['G002'], '“分散现实压力/生活仍在继续”构成独立的情感结果目标。'),
 ('C004', 'exclude', [], '流派口味背景（K-pop 与 R&B 交替），原文只描述听什么，未表达对产品或服务的要求方向，按口味背景不造需求。'),
 ('C005', 'exclude', [], '流派演变的历史叙述（青春期 pop→hip hop/R&B→rock/grunge），属个人经历，无期望状态。'),
 ('C006', 'keep', ['G003'], '开应用→歌单区→选单→shuffle→整单循环为同一操作流程，保留为一个核心动作目标。'),
 ('C007', 'keep', ['G014'], '95%/5% 的跨应用使用表明存在缺 mix 时的替代需要，整理为推断目标 G014。'),
 ('C008', 'keep', ['G004'], "情绪匹配检索有独立触发条件与验收（“exactly what I'm feeling”），单独成目标。"),
 ('C009', 'keep', ['G005'], '“心里有画面”的选歌情境与 C008 的触发条件不同，单独成目标。'),
 ('C010', 'uncertain', [], '转写为“please go check my playlist, please go add it like it”，无法确定是他人请求受访者查看歌单，还是受访者请他人查看；且频率极低（约一年一次），不足以确定目标。'),
 ('C011', 'exclude', [], '播客仅占 2%，原文只说“偶尔会听”，无改进或保持的要求。'),
 ('C012', 'keep', ['G009'], 'Jam 会话被明确称为喜欢的能力，保留为偏好强度目标。'),
 ('C013', 'exclude', [], '“大家都说 Spotify 更好”是受访者自述的转换理由与信念，不构成对功能的要求；不把信念内容当作事实或目标。'),
 ('C014', 'keep', ['G006'], '发现新歌的完整路径与比较判断均有原文依据，作为独立目标。'),
 ('C015', 'exclude', [], '“目前没有做不到的事”是现状陈述，未提出改进要求，也无维持意图，排除。'),
 ('C016', 'keep', ['G007'], '定时停止与“入睡”使用目的明确，单独成目标。'),
 ('C017', 'keep', ['G008'], '创建他人可查看的歌单是被称赞的现状能力，保留为低强度目标（见问题 Q2）。'),
 ('C018', 'merge', ['G001'], '“总是需要背景声、不适于静音”与 C001/C002 为同一状态，电影/电视/广播作为兜底条件并入 G001。'),
 ('C019', 'keep', ['G010'], '“Made for you”各子功能与偏好明确，作为 G010 主候选。'),
 ('C020', 'merge', ['G010'], '命中率（10–12/20 对 3/20）是同一对象的质量口径，并入 G010 而非另立节点。'),
 ('C021', 'exclude', [], '对 premium 价格与免费版广告的评述是满意度/背景信息，未提出改变诉求（“happy with what I have”）。'),
 ('C022', 'keep', ['G012'], '首页推荐公开歌单是明确建议，保留建议强度。'),
 ('C023', 'keep', ['G013'], '相似听众推荐机制是独立提议，保留其不确定性。'),
 ('C024', 'merge', ['G003'], '“歌单不可或缺”只是对歌单能力的强度确认，动作已由 G003 承接，强度写入 G003 的 context。'),
 ('C025', 'keep', ['G011'], '环境音被列为三要素之一，单独成目标。'),
 ('C026', 'merge', ['G010'], '“Made for you 是三大最重要功能之一”确认 G010 的必要性，并入其 context。'),
 ('C027', 'exclude', [], '歌曲类别（电影歌曲、Bollywood、音乐剧、独立音乐人）是对“歌曲”范围的说明，属内容口味，未形成要求。'),
]
assert len(entries) == len(cands)

source_checks = [
 ('S1', [('DOC005:T007', "Music almost all the time, but not every moment. I'm awake."),
         ('DOC005:T011', "I still need to have something playing in the background at all.")],
  ['C001', 'C002'], ['G001'], 'represented', '两句共同支撑“持续背景声+压力期例外”，已并入 G001。'),
 ('S2', [('DOC005:T079', "I would still need something. So I'm someone who doesn't really do well with silence in the background.")],
  ['C018'], ['G001'], 'represented', '“不适于静音”与替代媒介作为 G001 的兜底条件保留。'),
 ('S3', [('DOC005:T033', "when I'm feeling a particular way. And then I need some songs to find exactly what I'm feeling.")],
  ['C008', 'C009'], ['G004', 'G005'], 'represented', '同一轮内两种不同触发情境分别落到情绪匹配与画面匹配两个目标。'),
 ('S4', [('DOC005:T035', "please go check my playlist, please go add it like it")],
  ['C010'], [], 'uncertain', '转写歧义导致请求方向不明，保留待确认，不升级为支持。'),
 ('S5', [('DOC005:T047', 'So the reason I started Spotify is because everyone kept saying that.')],
  ['C013'], [], 'excluded', '这是受访者对转换原因的信念自述，不是功能要求。'),
 ('S6', [('DOC005:T063', "I actually don't think so. I mean, there were a lot of things when I was on apple music that I wanted to, that I couldn't get done.")],
  ['C015'], [], 'excluded', '回答“是否有做不到的事”，结论为当前无受阻任务，无目标意图。'),
 ('S7', [('DOC005:T091', "But for me, I think I'm happy with what I have."),
         ('DOC005:T089', "I feel like it's worth the price.")],
  ['C021'], [], 'excluded', '满意度陈述，无改变或保持的明确要求。'),
 ('S8', [('DOC005:T105', 'So those 3 things are my most important features in spotify.')],
  ['C024', 'C025', 'C026'], ['G003', 'G011', 'G010'], 'represented', '三要素分别并入歌单、环境音、Made for you 三个目标（歌单与 Made for you 以 context 承接强度）。'),
 ('S9', [('DOC005:T019', 'I like K-pop. I like R and B. Those are my 2, I alternate between one of the 2'),
         ('DOC005:T109', 'I also like listening to songs, from musicals, and maybe just from independent artists.')],
  ['C004', 'C027'], [], 'excluded', '流派与歌曲类别属口味背景，原文未表达服务应如何满足。'),
 ('S10', [('DOC005:T043', "2% of the time. So it's very, very off.")],
  ['C011'], [], 'excluded', '播客占比极低且仅描述行为，无要求。'),
 ('S11', [('DOC005:T085', 'I would say the chances go up to around 10 to 12 songs out of 20.')],
  ['C020'], ['G010'], 'represented', '命中率作为 G010 的质量口径合并保留。'),
 ('S12', [('DOC005:T031', "Sometimes spotify don't have specific mixes that maybe I find on the Internet or something.")],
  ['C007'], ['G014'], 'represented', '跨应用行为推断为“取得缺失 mix”的目标 G014，标为 inferred。'),
]

windows_all = [w['window_id'] for w in wins]
passes = [{'pass_id': 'P1', 'kind': 'initial', 'context': 'isolated', 'status': 'completed',
           'window_results': [{'window_id': w, 'status': 'processed', 'reason': ''} for w in windows_all]}]

ledger = {
 'model': 'unknown', 'temperature': 'unknown', 'budget': '1 initial pass + <=2 repair rounds',
 'usage': 'unknown',
 'skill_revision': 'a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f',
 'prompt_revision': 'task-prompt-v1', 'planned_passes': 1,
 'stop_reason': '按 4 轮窗口/步长 2 完整处理 57 个窗口并完成全篇校正；补查未再发现新的、有依据的意图，按预算停止。',
 'passes': passes,
 'full_context_review': {'status': 'completed',
   'reason': '回查全部 116 轮：核对指代（T013 的 it/T055 的 that/T067 的 Scott/T099 的 they）、问答范围（T033 的 70%/15%/15%/50% 自相矛盾处按 15%/15% 两个情境理解）、条件继承（T011 考试期、T079 流媒体不可用）、让步与例外（T069 不确定 Apple Music 是否已更新、T101/T103 对算法效果存疑）、相反证据（T063 无受阻任务、T091 满意现状）。'},
 'entries': [{'candidate_id': c, 'disposition': d, 'final_goal_ids': ids, 'reason': r} for c, d, ids, r in entries],
 'source_checks': [{'check_id': cid,
                    'evidence_candidates': [{'source_id': s, 'quote': q} for s, q in evs],
                    'candidate_ids': cs, 'final_goal_ids': gs, 'outcome': oc, 'reason': r}
                   for cid, evs, cs, gs, oc, r in source_checks],
}

# ---- 建模判断 ----
relations = [
 {'relation_id': 'R1', 'source_id': 'G003', 'target_id': 'G001', 'type': 'operationalization',
  'status': 'supported', 'conditions': ['when the stakeholder starts listening from a saved playlist'],
  'assumptions': ['循环整张歌单使播放不中断，符合“背景声持续”的目的'],
  'rationale': '把已保存歌单设为 shuffle 并在结束后循环，是受访者自述的、用于让音乐持续播放的具体方式，服务 G001 的持续背景声目的。',
  'evidence_ids': [],
  'evidence_quotes': [{'source_id': 'DOC005:T027', 'quote': 'I put it on shuffle. and then I put it on a repeat once the entire playlist is over.', 'role': 'basis'}]},
 {'relation_id': 'R2', 'source_id': 'G001', 'target_id': 'G002', 'type': 'contribution',
  'status': 'supported', 'conditions': [], 'assumptions': [],
  'rationale': '受访者把持续播放的背景音乐说成“分散现实压力”的来源，故 G001 对 G002 有正向帮助；仅为帮助，不主张必然带来该情绪结果。',
  'evidence_ids': [],
  'evidence_quotes': [{'source_id': 'DOC005:T013', 'quote': 'I think it kind of distracts me from the stress of the real world.', 'role': 'basis'}]},
 {'relation_id': 'R3', 'source_id': 'G010', 'target_id': 'G006', 'type': 'contribution',
  'status': 'supported', 'conditions': [], 'assumptions': ['受访者所说的“Discover new”指通过 Made for you 发现新歌'],
  'rationale': '受访者在描述 Made for you 之后紧接着说“Discover new…I really like that part”，表明个性化 mix 帮助其发现新歌，服务 G006。',
  'evidence_ids': [],
  'evidence_quotes': [{'source_id': 'DOC005:T083', 'quote': 'Discover new. I really like that part about spot, spotify.', 'role': 'basis'}]},
 {'relation_id': 'R4', 'source_id': 'G011', 'target_id': 'G001', 'type': 'contribution',
  'status': 'proposed', 'conditions': ['when the stakeholder wants background sound rather than songs'], 'assumptions': ['环境音被当作背景声的一种来源'],
  'rationale': '环境音在 T105 中被描述为“有时想听”，与持续背景声的目的相关；但原文未直接说明其用于维持全天背景声，故标 proposed。',
  'evidence_ids': [],
  'evidence_quotes': [{'source_id': 'DOC005:T105', 'quote': 'sometimes I like to listen to ambient noise', 'role': 'basis'}]},
]

groups = [
 {'group_id': 'GR1', 'parent_id': 'G001', 'child_ids': ['G003', 'G011'], 'kind': 'and',
  'status': 'proposed', 'completeness': 'partial',
  'rationale': '曾考虑“歌单循环 + 环境音”是否共同足以支撑 G001 的持续背景声：两者都能产生持续音频，但只覆盖日常歌单与环境音两种来源，未覆盖情绪匹配检索与流媒体不可用时的兜底，异常场景存在缺口，故不成立。',
  'assumptions': ['把“持续背景声”视为可由多种音频来源共同满足的状态'],
  'evidence_ids': [],
  'evidence_quotes': [{'source_id': 'DOC005:T079', 'quote': "But I always need something playing in the background.", 'role': 'basis'}],
  'relation_ids': ['R1', 'R4'],
  'checks': [
    {'kind': 'normal', 'origin': 'analysis_assumption',
     'scenario': '日常想听歌时打开已保存歌单循环播放，或在只需要背景声时播放环境音',
     'outcome': 'supports',
     'rationale': '两种来源都能让音频持续播放，正常情形下该组对父目标有正向贡献。'},
    {'kind': 'exception', 'origin': 'analysis_assumption',
     'scenario': '受访者想听与当下情绪精确匹配的公开歌单（T033），或流媒体应用完全不可用只能改用电影、电视、广播（T079）',
     'outcome': 'counterexample',
     'rationale': '该组只有歌单循环与环境音两项，无法覆盖情绪匹配检索和外部媒介兜底，异常情形下不能保证背景声持续，故不足以声称共同充分。'}]},
]

questions = [
 {'target_type': 'group', 'target_id': 'GR1',
  'message': '候选组只含歌单循环与环境音，异常场景（情绪匹配检索、流媒体不可用）存在缺口，是否接受其不成立，或需补入其他子目标？'},
 {'target_type': 'goal', 'target_id': 'G001',
  'message': '把“清醒时几乎全程播放”“压力期仍需背景声”“流媒体不可用时的替代媒介”合并为一个目标是否合适，还是应拆出独立的避免静音目标？'},
 {'target_type': 'goal', 'target_id': 'G008',
  'message': '“创建他人可查看的歌单”是必需能力，还是仅对现有功能的偏好？原文只说“quite easy”，未表达强制程度。'},
 {'target_type': 'goal', 'target_id': 'G009',
  'message': 'Jam 会话仅被称赞为“really cool”，是否应保留为目标，还是作为社交偏好的背景信息？'},
 {'target_type': 'goal', 'target_id': 'G013',
  'message': '受访者本人对算法建议效果存疑（“not sure how much it would work”），该目标是否应按待确认处理？'},
 {'target_type': 'relation', 'target_id': 'R4',
  'message': '环境音是否真的用于维持全天背景声？原文只说“sometimes I like to listen”，支撑较弱，故标 proposed。'},
 {'target_type': 'model', 'target_id': 'DOC005-goal-model',
  'message': '全篇未找到可声称“共同充分”的 AND 精化组：候选 GR1 在异常场景出现反例，是否接受 0 个成立组的结论？'},
 {'target_type': 'goal', 'target_id': 'G007',
  'message': '已检查 G007 与 G001 的联系但无依据：睡眠定时会主动停止播放（T065/T067），与“持续背景声”方向相反，故不建边。'},
 {'target_type': 'goal', 'target_id': 'G004',
  'message': '已检查 G004→G002 但无依据：情绪精确匹配（T033）与“分散现实压力”（T013）是两个情境，原文未把前者说成为了后者，故不建边。'},
 {'target_type': 'goal', 'target_id': 'G014',
  'message': '已检查 G014→G006 但无依据：缺 mix 时改用 YouTube Music（T031）与“搜歌→听相似→比较”的发现路径（T055）不同，原文无因果句，故不建边。'},
 {'target_type': 'goal', 'target_id': 'G012',
  'message': '已检查 G012→G006 与 G013→G004 但无依据：两项建议的动机原文写作“different perspective”（T099），未说用于发现新歌或情绪匹配，故不建边。'},
 {'target_type': 'goal', 'target_id': 'G008',
  'message': '已检查 G008 与 G009 之间但无依据：两者同属社交功能，原文没有“一个帮助另一个”的原句，同主题不连边。'},
 {'target_type': 'goal', 'target_id': 'G006',
  'message': '已检查“父 G006 ← G010/G013”组候选但不成立：两条都是发现渠道，属 OR 替代而非共同满足；同理父 G001 ← G004/G005/G006 亦为替代关系，父 G002 与父 G010 无可分解子目标。'},
]

review_questions = [
 {'candidate_ids': ['G001'],
  'question': '持续背景声与“避免静音+替代媒介”是否应合并为一个目标？',
  'reason': '两者是同一期望状态的不同表述，但合并后 statement 较长，需确认粒度。'},
 {'candidate_ids': [],
  'question': 'T035 的“please go check my playlist, please go add it like it”指谁请求谁？',
  'reason': '转写歧义，无法确定是社交请求目标还是他人请求；该片段按 uncertain 保留，不影响其他目标。'},
 {'candidate_ids': ['G013', 'G012'],
  'question': '两项目标均为对未来功能的建议，是否都需要保留？',
  'reason': 'G013 受访者自述不确定效果，G012 为软建议；保留建议强度但不升级为承诺。'},
]

decisions = {'relations': relations, 'groups': groups, 'questions': questions, 'reassessments': []}

spec = {
 'document_id': 'DOC005',
 'raw_candidates': cands,
 'goals': goals,
 'review_questions': review_questions,
 'limitations': [
   '访谈转写存在识别噪音：T005 自评“I think I would be a fool”、T067“Scott also has the starter jam”、T105“made for use”、T065“30Â min”等，相关处只引用可核验片段，个别词义（如 T035 的请求方向）保持不确定。',
   '单份单人访谈，未包含产品方或其他涉众确认；目标强度（尤其 G008/G009）只按受访者措辞保留。',
   '无法获知受访者使用该服务的实际频率数据，比例（95%/5%、70%/15%/15%、2%）均为受访者自报。'],
 'ledger': ledger,
 'decisions': decisions,
}

out = os.path.join(BASE, 'spec.json')
json.dump(spec, open(out, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('goals', len(goals), 'cands', len(cands), 'rel', len(relations), 'groups', len(groups))
