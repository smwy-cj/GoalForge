# -*- coding: utf-8 -*-
import json, os, sys

BASE = os.path.dirname(os.path.abspath(__file__))
SRC = json.load(open(os.path.join(BASE, "source", "DOC016.json"), encoding="utf-8"))
TURNS = {t["source_id"]: t["text"] for t in SRC["turns"]}
WINDOWS = json.load(open(os.path.join(BASE, "work", "source-windows.json"), encoding="utf-8"))["windows"]

def ev(sid, quote, role="basis"):
    return {"source_id": sid, "quote": quote, "role": role}

# (id, statement, actor, modality, context, origin, evidence, disposition, goals, entry_reason)
C = []
def c(cid, st, mod, ctx, org, evs, disp, goals, reason, actor="Stakeholder"):
    C.append(dict(candidate_id=cid, statement=st, actor=actor, modality=mod,
                  context=ctx, origin=org, evidence=evs, disposition=disp,
                  final_goal_ids=goals, entry_reason=reason))

c("C001", "Check the news daily on the Feedly web app to stay updated on world events.",
  "habitual, daily", ["Feedly web app"], "explicit",
  [ev("DOC016:T009", "I use the web app to check my news. daily."),
   ev("DOC016:T011", "just read through the Ab track of each news to get updated on everything that's happening around the world. On a daily basis", "context")],
  "merge", ["G001"], "与 G001 同为“每日通过该应用了解世界新闻”，核心动作与频率一致，合并保留。")

c("C002", "Avoid signing up for accounts on publisher sites by staying inside the Feedly app.",
  "habitual preference", ["publisher sites require accounts"], "explicit",
  [ev("DOC016:T011", "And then sometimes they require you to sign up for different accounts. That's why usually I just stay within the app")],
  "exclude", [], "这是为达成资讯更新而采取的手段与偏好，结果意图已由 G001、G004 承接；原文未把它表述为独立的避免型结果目标。")

c("C003", "Get the main content of each news item from its abstract without reading the full lengthy article.",
  "valued capability", ["Feedly abstract and minimal interface"], "explicit",
  [ev("DOC016:T027", "the feature abstract of each news that allows me to get the main content of each news without the need of reading through a lengthy article")],
  "merge", ["G004"], "这是快速大量获取资讯的实现特征，与 G004 的结果相同，合并到 G004 的语境。")

c("C004", "Get updated on the three categories (business, politics, programming).",
  "habitual", ["three configured categories"], "explicit",
  [ev("DOC016:T015", "And just want to get Updated on those 3 categories.")],
  "merge", ["G001"], "三类更新是 G001 的对象，合并保留三类范围。")

c("C005", "Keep track of stock market trends and stocks of interest.",
  "stated goal", ["as an investing enthusiast", "business category"], "explicit",
  [ev("DOC016:T015", "I want to keep track of the market train of of the stocks of interest")],
  "keep", ["G002"], "保留原意；原文 “market train” 依上下文按 market trend 理解，未增加额外指标。")

c("C006", "Keep track of politics because it is directly related to how the stock market will go.",
  "stated goal", ["politics category"], "explicit",
  [ev("DOC016:T015", "I also wanted to keep track of the politics. which is directly related to how the stock market will go")],
  "merge", ["G002"], "政治跟踪的理由是影响股市，与 G002 的股市跟踪同一目的，合并为该目标的条件。")

c("C007", "Constantly keep track of technology stocks such as Google, Robin Hood and Microsoft.",
  "stated habit", ["technology stocks"], "explicit",
  [ev("DOC016:T015", "Those are the tech stocks that I'm I'm keep. I'm constantly keeping keeping a track.")],
  "merge", ["G002"], "科技股是 G002 中 “stocks of interest” 的具体范围，合并保留示例但不固定为穷举清单。")

c("C008", "Use the three news categories primarily to influence stock trading decisions.",
  "confirmed purpose", ["stock trading hobby"], "explicit",
  [ev("DOC016:T016", "they are primarily to influence how you trade stocks", "context"), ev("DOC016:T017", "Exactly.")],
  "merge", ["G002"], "确认 G002 的目的（影响交易），合并为目的条件，不另立目标。")

c("C009", "Mark interesting news as read later when there is no time for a deeper dive.",
  "habitual use", ["no time for deeper dive"], "explicit",
  [ev("DOC016:T019", "whenever you are interested in a certain news, you and but you don't have to time to take a deeper dive")],
  "keep", ["G007"], "保留 read later 的核心动作与时间条件。")

c("C010", "Mark uninteresting news as read or hide it so that it is not shown again.",
  "habitual use", ["unwanted news in the feed"], "explicit",
  [ev("DOC016:T019", "you can pretty much mark mark those newss as read, or hide those news, and the app is capable of adjusting according to your choices over time")],
  "keep", ["G008"], "保留动作与“不再看到”的结果。")

c("C011", "The app learns the user's behavior and adjusts recommendations over time.",
  "reported current capability", ["recommendation algorithm"], "explicit",
  [ev("DOC016:T019", "So the app is also learning your user behavior itself.")],
  "exclude", [], "这是对现有能力的描述，未表达维持或改进意图；按目标边界不自动成为要求。")

c("C012", "Save news to a board so it can be circled back to later.",
  "reported feature", ["board feature"], "explicit",
  [ev("DOC016:T019", "or you can also save it to the board which allows you to circle back later as well.")],
  "exclude", [], "仅为功能描述；受访者实际主要用 read later，且 G016 明确希望合并两个保存入口，故不单独建目标。")

c("C013", "Use read later as the main revisit feature; rarely use mark as unread.",
  "reported habit", ["read later feature"], "explicit",
  [ev("DOC016:T021", "So in the most frequent 2 features that use is read later, and another one is mark as read or hide, so I don't have to view it again.")],
  "merge", ["G007"], "确认 read later 是主要使用方式，合并为 G007 的使用强度说明。")

c("C014", "Keep the app minimal so that regular content is not crowded out.",
  "appreciation of current quality", ["minimalist interface"], "explicit",
  [ev("DOC016:T023", "it really serves as a minimalism app, where you pretty much pick the the medias that you're interested in")],
  "exclude", [], "这是对现有优点的欣赏，未提出维持或改进要求；仅作为 G004 的背景，不升级为目标。")

c("C015", "Stay up to date with business, politics and programming, for the stock hobby and the software engineering job.",
  "stated main goal", ["daily use"], "explicit",
  [ev("DOC016:T025", "the main goals for using this web app is to stay up to date with business, politics and programming."),
   ev("DOC016:T025", "They are all related to my stock buying hobby and also the programming news in particular is highly related to my job as a software engineer.")],
  "split", ["G001", "G002", "G003"], "同一句含总体资讯更新及两个独立目的（股市、职业）；G001 承接总体更新，G002/G003 分别承接股市与职业目的，另有候选补充支撑。")

c("C016", "Gather as much information as possible within the limited morning reading time.",
  "stated practice", ["limited morning time"], "explicit",
  [ev("DOC016:T027", "gather as much information as possible within my limited morning time")],
  "merge", ["G004"], "与 G004 同一“短时间内尽量多获取”的结果，合并保留时间条件。")

c("C017", "Read as much content and grasp as many articles as possible within a short period of time.",
  "stated logic", ["short reading period"], "explicit",
  [ev("DOC016:T029", "read as much content and grasp as many articles as I can within a short period of time")],
  "keep", ["G004"], "保留核心动作（快速大量阅读）与数量/时间限定。")

c("C018", "Piece information together to understand what is going on around the world.",
  "stated logic", ["short reading period"], "explicit",
  [ev("DOC016:T029", "so that I can sort of piece everything together and make certain logic behind what is exactly is going on around the world.")],
  "keep", ["G005"], "保留“整合信息以理解世界”的核心结果。")

c("C019", "Sample available news so as to choose where to spend reading time.",
  "confirmed purpose", ["feed browsing"], "explicit",
  [ev("DOC016:T028", "most interested in sampling the available news so that you can choose to use your time wisely when diving into the things that interest you the most", "context"),
   ev("DOC016:T029", "Exactly so.")],
  "merge", ["G004"], "抽样以分配时间属于 G004 的快速浏览结果，合并；不另造优先级目标。")

c("C020", "Check when news was posted to judge whether overnight or overseas news has not yet affected the stock market.",
  "habitual check", ["article timestamp"], "explicit",
  [ev("DOC016:T031", "It's probably a news that that was happened that happened overnight, and it might be a oversea news or so that the impact of such news might not might not have taken effect in the stock market")],
  "keep", ["G006"], "保留发布时间判断与“是否已影响市场”的结果。")

c("C021", "Scroll down from the top of the feed when opening the app.",
  "workflow step", ["opening the app"], "explicit",
  [ev("DOC016:T031", "I would just start scrolling down from the top.")],
  "exclude", [], "这是操作步骤，不是独立结果意图；其目的由 G004/G005 承接。")

c("C022", "Mark the current batch as read to refresh and load a new batch of news.",
  "workflow step", ["feed refresh"], "explicit",
  [ev("DOC016:T031", "it will refresh, and load me another new batch of news.")],
  "exclude", [], "刷新取新批次是浏览手段，非独立结果目标；不作为节点。")

c("C023", "Click read later for an article believed worth diving into.",
  "habitual use", ["article worth deeper reading"], "explicit",
  [ev("DOC016:T031", "this time I will hover. I will hover over that news and then click the read later, button.")],
  "merge", ["G007"], "与 G007 同一保存动作，合并保留触发条件（值得深读）。")

c("C024", "Avoid reading anything related to a topic already judged uninteresting.",
  "mental rule", ["duplicate coverage across media"], "explicit",
  [ev("DOC016:T033", "But you kind of sort of main mental memo that I don't want to read anything related to that.")],
  "exclude", [], "这是对重复内容的规避心理与障碍应对，未提出可满足的状态或功能要求；相关功能诉求见 G017。")

c("C025", "Recognize repeated articles quickly by their image.",
  "coping strategy", ["repeated images"], "explicit",
  [ev("DOC016:T033", "the quickest way to identify it. Is buying the image of that news.")],
  "exclude", [], "这是识别重复内容的个人技巧，不是期望达到的状态；不建目标。")

c("C026", "Scrolling is largely caused by duplicate articles published by different sources.",
  "confirmed cause", ["duplicate coverage"], "explicit",
  [ev("DOC016:T034", "some of the scrolling is due to duplicate articles published by different sources", "context"), ev("DOC016:T035", "Exactly.")],
  "exclude", [], "这是对障碍成因的确认，不是目标；作为 G004/G017 的背景。")

c("C027", "Gather information from an earlier related article to piece the story together.",
  "stated practice", ["related earlier article"], "explicit",
  [ev("DOC016:T037", "So I need to gather information in that article as well.")],
  "merge", ["G005"], "这是服务 G005 的补读手段，合并为理解目标的条件/方式，不单列步骤。")

c("C028", "See both published time and received time for each article.",
  "reported feature use", ["article timeline"], "explicit",
  [ev("DOC016:T041", "It will actually give you detail of published and received time.")],
  "merge", ["G006"], "发布/接收时间是 G006 判断市场影响的依据，合并。")

c("C029", "Predict what might happen in the US stock market today from news timing.",
  "stated benefit", ["publish time vs market hours"], "explicit",
  [ev("DOC016:T041", "That allows me to kind of predict what might happen in this in the Us. Stock market to today")],
  "merge", ["G006"], "预测美股走势是 G006 的预期结果，合并；未声称预测准确率。")

c("C030", "No further improvement is needed for the date/time display workflow.",
  "satisfied statement", ["article timeline"], "explicit",
  [ev("DOC016:T043", "There isn't really much that I can ask for.")],
  "exclude", [], "这是满意/无进一步要求的陈述，不构成目标；用于核对 G006 无反例。")

c("C031", "Give the feed flexibility to exclude one topic type from a media while keeping other topics from the same media.",
  "complaint-embedded wish", ["recommendation algorithm"], "inferred",
  [ev("DOC016:T045", "the recommendation algorithm doesn't really give you the flexibility to say, Hey, I I don't like this type of news, but I do enjoy the news that is published by this media but related to other category.")],
  "keep", ["G017"], "保留抱怨中明确描述的希望能力（按主题区分同一媒体内容），标为推断目标。")

c("C032", "Mute a specific recommendation without unsubscribing from the whole media.",
  "complaint", ["recommendation algorithm"], "explicit",
  [ev("DOC016:T045", "the only way that you can mute a a recommendation from certain media is you can unsubscribe to that particular media. And to me that isn't really helpful.")],
  "merge", ["G017"], "与 G017 同一“主题级控制而非整体退订”的结果，合并。")

c("C033", "Save technical/programming articles to read later in detail so that no details are missed.",
  "stated use", ["technical/programming articles", "more free time"], "explicit",
  [ev("DOC016:T049", "those are the type of articles that I want to save and read later, when I have more free time, because I don't want to miss any details in that kind of news.")],
  "merge", ["G007"], "与 G007 同一保存-细读结果，合并并保留技术文章范围。")

c("C034", "Stay up to date in the industry as required of a programmer.",
  "stated requirement", ["software engineering job"], "explicit",
  [ev("DOC016:T049", "as a programmer you often are required to stay up to date in the industry at least")],
  "merge", ["G003"], "与 G003 同一职业性技术更新，合并；原文以 “often” 表示常态要求，未升级为绝对。")

c("C035", "the read later feature is mainly for technical articles related to programming.",
  "stated use", ["programming articles"], "explicit",
  [ev("DOC016:T049", "the read later feature is mainly for technical articles related to programming.")],
  "merge", ["G007"], "补充 G007 的对象范围（编程技术文章），合并。")

c("C036", "Add categories to the read later tab, such as business/finance and programming.",
  "proposal, moderate strength", ["read later tab"], "explicit",
  [ev("DOC016:T053", "Maybe by having different categories in the read. Later tab will be beneficial")],
  "keep", ["G009"], "保留明确提议及其建议强度（beneficial / great addition）。")

c("C037", "Add read-later articles to favorites.",
  "reported feature", ["read later tab"], "explicit",
  [ev("DOC016:T053", "from the read later, you can add things to your favorite.")],
  "exclude", [], "仅为现有功能描述，未表达目标；不建节点。")

c("C038", "Read-later articles are sorted from latest to newest.",
  "reported behavior", ["read later tab"], "explicit",
  [ev("DOC016:T053", "the read later articles are sorted by the latest to the newest")],
  "exclude", [], "仅为现状描述，未提出保持或修改意图；作为 G009 的背景。")

c("C039", "Notify the user in advance, before redirect, that an article requires a subscription or premium sign-in.",
  "explicit wish", ["before redirect to media site"], "explicit",
  [ev("DOC016:T057", "Feedly can notify me in advance that this article requires you to have a subscription or sign into your premium account of that media")],
  "keep", ["G010"], "保留提前提醒的动作、时点与条件（需订阅/登录）。")

c("C040", "Save the back-and-forth of opening an article only to discover a membership is required.",
  "stated benefit", ["paywalled media"], "explicit",
  [ev("DOC016:T057", "so that back and forth is can be saved")],
  "merge", ["G010"], "这是 G010 的预期收益，合并；不另立避免目标。")

c("C041", "Avoid losing the current feed position and knowledge of which articles were already viewed when the app refreshes.",
  "complaint-derived", ["returning from external article"], "inferred",
  [ev("DOC016:T059", "So I will lose the current progress of going down the list, and then knowing which article I have view, which article I haven't, and then I have to start from the top again.")],
  "keep", ["G011"], "由进度丢失的强烈负面描述与绕行目的推断出避免意图，保留为推断目标。")

c("C042", "The app should not refresh itself without warning when the user returns.",
  "complaint", ["returning to the app"], "explicit",
  [ev("DOC016:T059", "Then the app refreshes itself without any previous, without any warning.")],
  "merge", ["G011"], "无警告刷新是 G011 的触发条件，合并。")

c("C043", "Sometimes end up closing the web app entirely after the disruption.",
  "consequence", ["lost progress"], "explicit",
  [ev("DOC016:T061", "sometimes I end up just closing the web app once for all.")],
  "exclude", [], "这是进度丢失后的行为后果，不是期望结果；作为 G011 严重性的背景，不建目标。")

c("C045", "Avoid the New York Times login-then-subscribe flow when opening an article.",
  "example of friction", ["New York Times articles"], "explicit",
  [ev("DOC016:T065", "you'll be prompted by to create a free account or login")],
  "merge", ["G010"], "这是 G010 所针对的典型收费流程实例，合并为条件示例，不另建媒体专属目标。")

c("C046", "Return to the app without reading the full article when declining to subscribe.",
  "consequence", ["paywalled article"], "explicit",
  [ev("DOC016:T067", "you are left with no choice but going back to the web web app without reading the full article that you are interested in.")],
  "exclude", [], "这是拒绝订阅后的结果，不是目标；与 G010/G011 相关但不单列。")

c("C047", "Never click the view-article button for media known to require a subscription.",
  "workaround, explicit", ["known paywalled media"], "explicit",
  [ev("DOC016:T071", "I just never click on those you know. View article button")],
  "keep", ["G012"], "保留明确的行为意图与对象范围（已知需订阅的媒体）。")

c("C048", "Avoid going back and forth between web pages to prevent refresh and progress loss.",
  "stated purpose", ["known paywalled media"], "explicit",
  [ev("DOC016:T071", "I will avoid you know, re going back back and forth between different web pages.")],
  "merge", ["G012"], "这是 G012 的目的，合并；进度丢失另由 G011 承接。")

c("C049", "Identify the set of media that will most likely require a subscription.",
  "prerequisite", ["known paywalled media"], "explicit",
  [ev("DOC016:T071", "I've identified in a set of medias that will most likely require a subscription")],
  "merge", ["G012"], "识别媒体集合是 G012 的前提，合并为条件。")

c("C050", "Avoid displaying raw developer/HTTP status codes in the article link when a provider API is down.",
  "complaint", ["provider API down"], "explicit",
  [ev("DOC016:T075", "Http responses and display those directly in the article link itself")],
  "keep", ["G018"], "保留故障情境与“不显示原始状态码”的结果，替代形式标为推断。")

c("C051", "Articles fail to load correctly when a news provider API is down.",
  "reported malfunction", ["provider API down"], "explicit",
  [ev("DOC016:T075", "It just ended up not loading the article correctly")],
  "merge", ["G018"], "与 G018 同一故障情境；目标聚焦于可理解的呈现，不把“永不失败”扩为要求。")

c("C052", "Status codes can only be understood by developers, not regular news readers.",
  "stated reason", ["status codes"], "explicit",
  [ev("DOC016:T077", "those code can basically only be understood by developers, but not by regular news readers.")],
  "merge", ["G018"], "这是 G018 的核心理由，合并。")

c("C053", "Agrees that status codes are not relevant to him as a user.",
  "confirmation", ["status codes"], "explicit",
  [ev("DOC016:T078", "it's not relevant to you as a user", "context"), ev("DOC016:T079", "Exactly.")],
  "merge", ["G018"], "确认 G018 的读者视角，合并。")

c("C054", "Provide a reading mode that reads the news list aloud.",
  "explicit wish", ["driving"], "explicit",
  [ev("DOC016:T081", "have a reading mode where, if I'm driving, it would just read through the list")],
  "keep", ["G013"], "保留朗读模式的核心动作与驾驶情境。")

c("C055", "Use a natural voice instead of robotic voices for read-aloud.",
  "explicit wish", ["read-aloud mode"], "explicit",
  [ev("DOC016:T081", "But instead of all those like robotic voices")],
  "merge", ["G013"], "声音自然度是 G013 的质量限定，合并。")

c("C056", "Listen to the news while driving to work.",
  "stated benefit", ["driving commute"], "explicit",
  [ev("DOC016:T083", "Because that allows me to listen to it when I'm driving in for work.")],
  "keep", ["G014"], "保留驾驶收听的动作与情境。")

c("C057", "Use time when unable to sit in front of the computer.",
  "stated benefit", ["driving"], "explicit",
  [ev("DOC016:T083", "that will allow me to utilize the time where I cannot actively sit in front of my computer")],
  "merge", ["G014"], "这是 G014 的时间利用结果，合并。")

c("C058", "Have more flexibility on when to read the news.",
  "stated benefit", ["listening"], "explicit",
  [ev("DOC016:T085", "it gives me more flexibility on when to read the news")],
  "merge", ["G014"], "时间灵活性是 G014 的结果，合并。")

c("C059", "Utilize otherwise occupied time for news.",
  "stated benefit", ["driving and other tasks"], "explicit",
  [ev("DOC016:T085", "it also gives me a sense of utilizing the times that will otherwise be occupied")],
  "merge", ["G014"], "与 G014 同一时间利用结果，合并。")

c("C060", "Spend more time learning the news and branch out to other news relevant to life.",
  "confirmed interviewer summary", ["listening"], "explicit",
  [ev("DOC016:T086", "it might allow you to branch out into other news. That's relevant to your life.", "context"), ev("DOC016:T087", "Exactly.")],
  "merge", ["G014"], "这是对 G014 扩展收益的确认，合并为动机，不另立泛化目标。")

c("C061", "Browse the news while walking the dog on remote working days.",
  "habitual context", ["remote day", "morning walk"], "explicit",
  [ev("DOC016:T091", "if I'm working a remote day, then I will most likely browse the news when I'm walking my dog in the morning.")],
  "merge", ["G014"], "遛狗是 G014 的收听/浏览情境，合并。")

c("C062", "Use the web app and mobile app about equally (50/50).",
  "usage fact", ["web and mobile apps"], "explicit",
  [ev("DOC016:T091", "My time between the web app and the mobile app are pretty much split. 50 and 50")],
  "exclude", [], "这是使用分布事实，不是目标；仅说明移动端可用。")

c("C063", "Treat read-aloud as the highest-priority improvement.",
  "priority statement", ["read-aloud feature"], "explicit",
  [ev("DOC016:T093", "Definitely. The reading the news out loud.")],
  "merge", ["G013"], "优先级是 G013 的强度限定，合并。")

c("C064", "Listen to news during working out and other hands-on tasks.",
  "stated benefit", ["working out", "hands-on activities"], "explicit",
  [ev("DOC016:T093", "during a lot of other tasks such as working out")],
  "merge", ["G014"], "与 G014 同一多情境收听结果，合并。")

c("C065", "Consume more information while doing other things.",
  "stated benefit", ["hands-on activities"], "explicit",
  [ev("DOC016:T093", "allows me to pretty much consume more information while doing other stuff.")],
  "merge", ["G014"], "这是 G014 的信息获取收益，合并。")

c("C066", "Keep only one save option instead of both save-for-later and read-later/save-to-board.",
  "personal opinion", ["two overlapping save features"], "explicit",
  [ev("DOC016:T095", "I feel like the say, for later and read later option. You just need one of those.")],
  "keep", ["G016"], "保留“只要一个保存入口”的偏好；强度限定为个人意见。")

c("C067", "The two save options achieve the same thing and are duplicative.",
  "stated reason", ["two save features"], "explicit",
  [ev("DOC016:T095", "because they pretty much achieve the same thing")],
  "merge", ["G016"], "这是 G016 的理由，合并。")

c("C068", "Having both save options is sometimes confusing.",
  "complaint", ["save-to-board requires creating a board"], "explicit",
  [ev("DOC016:T097", "Yes, it's sometimes confusing")],
  "merge", ["G016"], "混淆是 G016 的问题依据，合并。")

c("C069", "Prefer the simpler, more streamlined save-for-later option.",
  "confirmed preference", ["two save features"], "explicit",
  [ev("DOC016:T098", "the safer later option is a little more streamlined, and you prefer the simple one", "context"), ev("DOC016:T099", "Exactly.")],
  "merge", ["G016"], "偏好更简洁入口是 G016 的选择方向，合并。")

c("C070", "Keep the platform's abstract presentation and minimalist level.",
  "appreciation of strengths", ["platform strengths"], "explicit",
  [ev("DOC016:T101", "the platform is is very good at keeping things at a minimalism level")],
  "exclude", [], "这是对现有优点的评价，未提出维持要求；不升级为目标。")

c("C071", "Quickly browse as many news sources as possible.",
  "confirmed goal summary", ["feed browsing"], "explicit",
  [ev("DOC016:T102", "being able to quickly browse as many new sources as you can", "context"), ev("DOC016:T103", "Exactly.")],
  "merge", ["G004"], "这是对 G004 的确认性总结，合并。")

c("C072", "Understand what is going on around the world within 10-15 minutes of reading time.",
  "success criterion", ["10-15 minute reading session"], "explicit",
  [ev("DOC016:T105", "understand what exactly is going on around the world within 1015")],
  "merge", ["G005"], "与 G005 同一理解结果并保留时间限定；转写 “1015Â min” 按上下文读作 10–15 分钟。")

c("C073", "Get caught up with the latest financial and political news.",
  "success criterion", ["reading session"], "explicit",
  [ev("DOC016:T105", "get caught up with the latest financial news. Politic news")],
  "merge", ["G001"], "“跟上最新财经/政治新闻”是 G001 的日常更新结果，合并；不另立重复目标。")

c("C074", "Discuss trending events with coworkers when arriving at work.",
  "success criterion", ["workplace"], "explicit",
  [ev("DOC016:T105", "just simply be able to discuss the trending events with my Co. Worker when I get into work")],
  "keep", ["G015"], "保留与同事讨论热点事件的核心结果。")

c("C075", "Have common topics with coworkers by staying current.",
  "stated purpose", ["coworker discussion"], "explicit",
  [ev("DOC016:T107", "so that you will have a common topics with your coworker")],
  "merge", ["G015"], "共同话题是 G015 的目的，合并。")

c("C076", "Stay up to date on the latest hot topics in the US and worldwide.",
  "stated importance", ["hot topics"], "explicit",
  [ev("DOC016:T107", "The ability to stay up to date to the latest hot topics. within the Us or around the world is also important")],
  "merge", ["G015"], "保持热点更新是 G015 的手段，合并为条件，不另立泛化资讯目标。")

c("C077", "The platform also serves a social need beyond finance.",
  "confirmation", ["social use"], "explicit",
  [ev("DOC016:T109", "it also serves that as a as a need for using the web app.")],
  "merge", ["G015"], "确认社交用途，合并为 G015 的依据。")

c("C078", "The interview has covered daily use and all scenarios so far.",
  "closing statement", ["interview end"], "explicit",
  [ev("DOC016:T111", "We have pretty much covered in the day to day use")],
  "exclude", [], "收尾陈述，无目标内容。")

# ---------------- goals ----------------
G = []
def g(gid, st, ctx, org, evs, label, rationale, supported, assumptions=None, steps=None, inference=None):
    G.append(dict(candidate_id=gid, statement=st, actor="Stakeholder", context=ctx,
                  origin=org, inference=inference, evidence=evs,
                  judgment=dict(label=label, rationale=rationale,
                                supported_parts=supported,
                                unsupported_parts=[],
                                assumptions=assumptions or [],
                                reasoning_steps=steps or [])))

g("G001", "Keep up to date daily with business, politics and programming news.",
  ["daily use of the Feedly web app and its mobile app"], "explicit",
  [ev("DOC016:T025", "the main goals for using this web app is to stay up to date with business, politics and programming."),
   ev("DOC016:T009", "I use the web app to check my news. daily.")],
  "direct",
  "T025 明确把“stay up to date with business, politics and programming”说成使用该应用的主要目标，T009 补充每日检查；主体、三类对象与日常频率一致。",
  ["主体为受访者本人", "对象为 business / politics / programming 三类", "频率为 daily"])

g("G002", "Track stock market trends and stocks of interest in order to inform stock trading.",
  ["business and politics categories", "as an investing enthusiast"], "explicit",
  [ev("DOC016:T015", "I want to keep track of the market train of of the stocks of interest"),
   ev("DOC016:T016", "they are primarily to influence how you trade stocks", "context"),
   ev("DOC016:T017", "Exactly.")],
  "direct",
  "T015 明确要跟踪市场趋势与关注的股票，T016/T017 确认这些类别主要用于影响股票交易；未增加收益或准确率要求。转写 “market train” 按上下文理解为 market trend。",
  ["对象为市场趋势与关注的股票", "目的为影响股票交易决策"],
  ["“train” 为转写错误，按上下文按 trend 理解"])

g("G003", "Stay current in the technology industry for the work as a software engineer.",
  ["programming category", "software engineering job"], "explicit",
  [ev("DOC016:T025", "the programming news in particular is highly related to my job as a software engineer. So it's always beneficial for me to stay up to date in the current. Tech industry."),
   ev("DOC016:T049", "as a programmer you often are required to stay up to date in the industry at least")],
  "direct",
  "T025 明说编程新闻与软件工程师工作高度相关、保持技术行业更新有益；T049 补充这是程序员的常态要求（often，未升级为绝对）。",
  ["对象为技术行业动态", "目的为软件工程师工作"])

g("G004", "Grasp as many articles as possible within a short period of reading.",
  ["limited morning reading time", "using the article abstract"], "explicit",
  [ev("DOC016:T029", "read as much content and grasp as many articles as I can within a short period of time"),
   ev("DOC016:T027", "gather as much information as possible within my limited morning time")],
  "direct",
  "T029 明说在短时间内尽量多读、多掌握文章；T027 补充时间限制为有限的早晨时段。",
  ["动作是快速阅读/掌握文章", "限定为 short period / limited morning time", "未设具体篇数阈值"])

g("G005", "Understand what is going on around the world by piecing information together within about 10-15 minutes of reading.",
  ["short reading session of roughly 10-15 minutes"], "explicit",
  [ev("DOC016:T029", "so that I can sort of piece everything together and make certain logic behind what is exactly is going on around the world."),
   ev("DOC016:T105", "understand what exactly is going on around the world within 1015")],
  "direct",
  "T029 明说整合信息以理解世界局势；T105 把 10–15 分钟阅读时间内理解世界列为成功标准。转写 “1015Â min” 按上下文读作 10–15 分钟。",
  ["结果为理解世界局势", "方式为把信息拼合起来", "时间限定约 10–15 分钟"],
  ["转写 “1015Â min” 按 10–15 分钟理解"])

g("G006", "Check each article's publish and receive time to judge whether the news has already affected the US stock market.",
  ["article list shows media and publish/receive time on hover"], "explicit",
  [ev("DOC016:T041", "It will actually give you detail of published and received time."),
   ev("DOC016:T041", "That allows me to kind of predict what might happen in this in the Us. Stock market to today")],
  "direct",
  "T041 明说悬停可见发布/接收时间，并据此判断日本等市场消息是否尚未影响美股、进而推测当天美股走势；T031 同样以发布时间判断隔夜消息。",
  ["动作是查看发布时间/接收时间", "结果为判断是否已影响美股并推测当天走势"])

g("G007", "Save articles of interest for later reading, especially technical/programming articles that need to be read in detail.",
  ["when there is no time for a deeper dive", "technical/programming articles"], "explicit",
  [ev("DOC016:T019", "whenever you are interested in a certain news, you and but you don't have to time to take a deeper dive"),
   ev("DOC016:T049", "those are the type of articles that I want to save and read later, when I have more free time, because I don't want to miss any details in that kind of news.")],
  "direct",
  "T019 说明 read later 用于无时间深读时保存感兴趣新闻；T049 明说技术/编程文章保存到有空时细读，因为不想漏掉细节。",
  ["动作是保存为 read later", "主要对象为技术/编程文章", "目的为有空时细读、不漏细节"])

g("G008", "Mark uninteresting news as read or hide it so that it is not shown again.",
  ["unwanted or uninteresting news in the feed"], "explicit",
  [ev("DOC016:T019", "you can pretty much mark mark those newss as read, or hide those news, and the app is capable of adjusting according to your choices over time"),
   ev("DOC016:T021", "another one is mark as read or hide, so I don't have to view it again.")],
  "direct",
  "T019 与 T021 都明确描述把不感兴趣的新闻标记为已读或隐藏，目的/结果是以后不再看到。",
  ["动作为 mark as read 或 hide", "结果为不再看到该新闻"])

g("G009", "Organize saved read-later articles into categories such as business/finance and programming.",
  ["read later tab is currently sorted newest-first without topic categories", "proposed as beneficial, not a firm requirement"], "explicit",
  [ev("DOC016:T053", "Maybe by having different categories in the read. Later tab will be beneficial"),
   ev("DOC016:T053", "So I I believe that will be a great addition to the Re. Later board.")],
  "direct",
  "T053 明确提出给 read later 增加不同分类会是 beneficial / great addition，并举例财经类与编程类；强度为建议而非强制。",
  ["对象为 read later 文章", "提议按主题分类", "强度为 beneficial / great addition"])

g("G010", "Be notified in advance, before being redirected to a media site, that the article requires a subscription or premium sign-in.",
  ["before redirecting to the media site"], "explicit",
  [ev("DOC016:T057", "Feedly can notify me in advance that this article requires you to have a subscription or sign into your premium account of that media")],
  "direct",
  "T057 明确希望 Feedly 在跳转前提醒文章需要订阅或登录 premium 账户；时点与条件均与目标一致。",
  ["时点为跳转前", "条件为文章需要订阅/登录 premium 账户"])

g("G011", "Avoid losing the current feed position and reading progress when the app refreshes after returning from an external article.",
  ["returning to the app after opening an external article"], "inferred",
  [ev("DOC016:T059", "So I will lose the current progress of going down the list, and then knowing which article I have view, which article I haven't, and then I have to start from the top again."),
   ev("DOC016:T071", "to sort of get away from the refreshing and losing my progress")],
  "inferred",
  "T059 把无警告刷新、丢失浏览位置描述为会毁掉浏览体验的干扰；T071 的绕行明确以避开刷新和进度丢失为目的。原文未直接说“我希望避免”，但负面评价与规避行为构成正面推断依据。",
  ["抱怨点为返回后应用无警告刷新", "后果为丢失已看/未看位置并需从头开始", "绕行目的明确为避开该情境"],
  ["受访者未直接提出“避免丢失进度”的要求，推断其希望避免该结果", "不推断具体技术方案（如会话保持）"],
  ["识别抱怨中的负面结果", "核对绕行动机句是否指向同一结果", "按回避意图保留为 inferred 目标"],
  inference=dict(basis_candidate_ids=["G012"], reason="T071 的绕行以避开刷新与丢失进度为目的，说明避免该结果是其行动理由；结合 T059 的负面评价，推断其希望避免进度丢失。", assumptions=["受访者未直接提出该要求，但规避行为指向该结果", "不推断具体技术实现"]))

g("G012", "Avoid opening articles from media that are known to require a subscription.",
  ["media known to require a subscription"], "explicit",
  [ev("DOC016:T071", "I just never click on those you know. View article button")],
  "direct",
  "T071 明说自己已识别可能收费的媒体并且从不点击其 view article 按钮；动作、对象与避免意图一致。",
  ["对象为已知可能需订阅的媒体", "动作为不点击 view article"])

g("G013", "Have the app read news aloud in a natural, context-aware voice instead of a robotic voice.",
  ["while driving or doing hands-on tasks", "stated as the highest-priority improvement"], "explicit",
  [ev("DOC016:T081", "have a reading mode where, if I'm driving, it would just read through the list"),
   ev("DOC016:T081", "But instead of all those like robotic voices"),
   ev("DOC016:T093", "Definitely. The reading the news out loud.")],
  "direct",
  "T081 明确希望有朗读列表的 reading mode，并要求不是 robotic voices、要结合上下文；T093 称其为最高优先改进。",
  ["动作/能力为朗读新闻列表", "质量限定为自然、结合上下文而非机械音", "优先级为最高"])

g("G014", "Listen to news during driving, working out, or walking the dog so that otherwise occupied time is used.",
  ["driving commute", "working out", "walking the dog"], "explicit",
  [ev("DOC016:T083", "Because that allows me to listen to it when I'm driving in for work."),
   ev("DOC016:T083", "that will allow me to utilize the time where I cannot actively sit in front of my computer"),
   ev("DOC016:T093", "during a lot of other tasks such as working out")],
  "direct",
  "T083 明说可在开车时收听并利用无法坐在电脑前的时间；T093 补充健身、遛狗等 hands-on 场景，T085 补充时间灵活性。",
  ["场景为驾驶、健身、遛狗等 hands-on 活动", "结果为利用原本被占用的时间获取新闻"])

g("G015", "Discuss trending events with coworkers by staying current on the latest hot topics.",
  ["at work with coworkers"], "explicit",
  [ev("DOC016:T105", "just simply be able to discuss the trending events with my Co. Worker when I get into work"),
   ev("DOC016:T107", "so that you will have a common topics with your coworker")],
  "direct",
  "T105 把能与同事讨论热点事件列为成功标准；T107 说明保持热点更新是为了与同事有共同话题。",
  ["结果为与同事讨论热点事件", "手段为保持最新热点更新"])

g("G016", "Consolidate save-for-later and save-to-board into a single streamlined save option.",
  ["save-for-later and save-to-board both exist", "personal opinion, not a firm requirement"], "explicit",
  [ev("DOC016:T095", "I feel like the say, for later and read later option. You just need one of those."),
   ev("DOC016:T095", "because they pretty much achieve the same thing"),
   ev("DOC016:T099", "Exactly.")],
  "direct",
  "T095 明说两个保存选项只需一个、功能基本相同且是个人意见；T097 说二者造成混淆，T098/T099 确认偏好更简洁的 save for later。",
  ["对象为 save for later 与 save to board 两个入口", "结果为只保留一个更简洁入口", "强度为个人意见"])

g("G017", "Filter out specific topic types from a media while keeping other topics from the same media.",
  ["recommendation-driven feed"], "inferred",
  [ev("DOC016:T045", "the recommendation algorithm doesn't really give you the flexibility to say, Hey, I I don't like this type of news, but I do enjoy the news that is published by this media but related to other category.")],
  "inferred",
  "T045 抱怨算法无法区分同一媒体下不喜欢的主题与喜欢的主题，并说整体退订并非有帮助的替代；这构成对“按主题过滤、保留同媒体其他内容”能力的正面需求依据，但原文是抱怨而非直接功能请求。",
  ["现状为只能整体退订某媒体", "抱怨点为无法按主题区分同一媒体的内容"],
  ["受访者把该限制视为问题，推断其希望具备主题级过滤能力", "不推断具体过滤 UI 或规则"],
  ["定位抱怨句", "核对退订替代是否被视为不足", "按正面需求依据保留为 inferred 目标"],
  inference=dict(basis_candidate_ids=["G001"], reason="受访者按 business/politics/programming 三类消费新闻（G001），而 T045 指出无法在同一媒体内区分不喜欢的主题与喜欢的主题；按主题过滤服务于保持各类别资讯的相关性，故推断该目标。", assumptions=["抱怨隐含对主题级过滤能力的需求", "原文未直接提出功能请求", "不推断过滤 UI 或推荐规则"]))

g("G018", "Show a user-understandable indication, rather than raw HTTP status codes, when a news source API is down.",
  ["when a news provider API is down"], "inferred",
  [ev("DOC016:T075", "Http responses and display those directly in the article link itself"),
   ev("DOC016:T077", "those code can basically only be understood by developers, but not by regular news readers.")],
  "inferred",
  "T075 报告源 API 宕机时文章链接直接显示 400/500 状态码；T077 指出这些码只有开发者能懂、普通读者看不懂，T079 认同这对用户无意义。据此推断其希望看到读者可理解的提示，但原文未指定具体文案或形式。",
  ["故障情境为 provider API 宕机", "问题为直接显示开发者状态码", "依据为普通读者无法理解状态码"],
  ["受访者未直接提出替代形式，推断其希望有可理解的提示", "不推断具体错误文案、重试机制或界面位置"],
  ["定位故障描述", "核对“仅开发者能懂”的读者视角", "保留为 inferred 目标并标注替代形式未知"],
  inference=dict(basis_candidate_ids=["G005"], reason="T075/T077 指出源站故障时直接显示 400/500 状态码，普通读者无法理解，T079 认同这对用户无意义；理解新闻（G005）需要可读的信息而非开发码，故推断应以读者可理解的方式提示。", assumptions=["受访者未指定替代文案或形式", "不推断重试机制或界面位置"]))

# ---------------- questions ----------------
RQ = [
 dict(candidate_ids=["G011"], question="“避免刷新丢失进度”是由抱怨与绕行推断的目标，是否应作为目标保留，还是仅作为障碍记录？", reason="原文没有直接说希望避免，只有负面评价与 workaround。"),
 dict(candidate_ids=["G016"], question="“只保留一个保存入口”是产品要求还是个人偏好？", reason="原文限定 To my personal opinion，强度不足以当强制要求。"),
 dict(candidate_ids=["G017"], question="按主题过滤同一媒体内容是明确需求，还是对推荐算法的不满？", reason="原文是抱怨句，未直接提出功能请求。"),
 dict(candidate_ids=["G018"], question="源 API 宕机时应显示何种“可理解提示”？", reason="原文只说状态码对普通读者无意义，未指定替代形式。"),
 dict(candidate_ids=["G005"], question="10–15 分钟是硬性时间约束还是成功标准？", reason="原文在 success 描述中给出，未说明超时是否失败。"),
]

# ---------------- relations ----------------
REL = []
def r(rid, s, t, typ, status, rationale, quotes, cond=None, ass=None):
    REL.append(dict(relation_id=rid, source_id=s, target_id=t, type=typ, status=status,
                    conditions=cond or [], assumptions=ass or [], rationale=rationale,
                    evidence_ids=[], evidence_quotes=quotes))

r("R1", "G001", "G002", "contribution", "supported",
  "T025 把三类新闻与 stock buying hobby 直接关联：保持资讯更新有助于跟踪股市，故 G001 对 G002 有贡献；不声称足以保证交易收益。",
  [ev("DOC016:T025", "They are all related to my stock buying hobby")])
r("R2", "G001", "G003", "contribution", "supported",
  "T025 明说编程新闻与软件工程师工作高度相关，保持更新有益于职业；G001 对 G003 有贡献。",
  [ev("DOC016:T025", "the programming news in particular is highly related to my job as a software engineer.")])
r("R3", "G004", "G005", "operationalization", "supported",
  "T029 用 so that 把大量快速获取文章与服务“理解世界”的目的相连；G004 是 G005 的实现策略。",
  [ev("DOC016:T029", "read as much content and grasp as many articles as I can within a short period of time, so that I can sort of piece everything together")])
r("R4", "G006", "G002", "contribution", "supported",
  "T041 明说查看发布/接收时间使其能预测美股当天走势；G006 对 G002 有贡献。",
  [ev("DOC016:T041", "That allows me to kind of predict what might happen in this in the Us. Stock market to today")])
r("R5", "G007", "G003", "contribution", "supported",
  "T049 说明 read later 主要保存编程技术文章以便有空细读、不错过细节；这服务于保持技术行业更新（G003）。",
  [ev("DOC016:T049", "those are the type of articles that I want to save and read later, when I have more free time, because I don't want to miss any details in that kind of news.")])
r("R6", "G010", "G011", "contribution", "supported",
  "T057 明说提前订阅提示可省去来回跳转；避免无效跳转即避免返回时刷新丢进度，故 G010 对 G011 有贡献（含一步情境推断）。",
  [ev("DOC016:T057", "so that back and forth is can be saved")])
r("R7", "G012", "G011", "contribution", "supported",
  "T071 明说绕行目的是 get away from the refreshing and losing my progress；G012 对 G011 有直接贡献。",
  [ev("DOC016:T071", "to sort of get away from the refreshing and losing my progress")])
r("R8", "G013", "G014", "operationalization", "supported",
  "T083 用 Because that allows me to listen 说明朗读模式是开车收听的手段；G013 是 G014 的实现方式。",
  [ev("DOC016:T083", "Because that allows me to listen to it when I'm driving in for work.")])
r("R9", "G014", "G001", "contribution", "supported",
  "T093 明说收听使其能在做其他事时消费更多信息；G014 对 G001 的日常资讯更新有贡献。",
  [ev("DOC016:T093", "allows me to pretty much consume more information while doing other stuff.")])
r("R10", "G001", "G015", "contribution", "supported",
  "T107 明说保持热点更新是为了与同事有共同话题；G001 对 G015 有贡献。",
  [ev("DOC016:T107", "The ability to stay up to date to the latest hot topics. within the Us or around the world is also important, so that you will have a common topics with your coworker")])
r("R11", "G009", "G007", "contribution", "proposed",
  "T053 只说明分类会让 read later beneficial，未说明分类如何帮助细读；按“便于日后按主题找到待细读文章”推断有贡献，故标 proposed。",
  [ev("DOC016:T053", "Maybe by having different categories in the read. Later tab will be beneficial")],
  ass=["分类使编程类待读文章更容易在有空时被找到"])

# ---------------- groups: explicit empty with questions ----------------
GROUPS = []

DQ = [
 dict(target_type="model", target_id="DOC016-goal-model",
      message="精化组检查（父 G005，子 G004+G006）：G006 仅服务股市判断，不服务一般性理解；且该组无法覆盖跨来源矛盾/重复信息的整合，正常与异常场景均不能声称共同充分，故不建组。"),
 dict(target_type="model", target_id="DOC016-goal-model",
      message="精化组检查（父 G011，子 G010+G012）：两者是替代路径而非缺一不可，且都不能阻止应用自身无警告刷新；异常场景存在缺口，故不建组。"),
 dict(target_type="model", target_id="DOC016-goal-model",
      message="精化组检查（父 G014，子 G013）：单子目标不构成 AND 精化；收听还依赖移动端与音频输出，原文未提出相应目标，故不建组。"),
 dict(target_type="goal", target_id="G016",
      message="“只保留一个保存入口”是否应视为产品要求而非个人偏好？原文限定 To my personal opinion。"),
 dict(target_type="goal", target_id="G017",
      message="按主题过滤同一媒体内容是明确需求还是对现状的抱怨？原文未直接提出功能请求。"),
 dict(target_type="goal", target_id="G018",
      message="源 API 宕机时应显示何种可理解提示？原文只说状态码对普通读者无意义，未指定替代形式。"),
 dict(target_type="goal", target_id="G011",
      message="避免刷新丢失进度是由抱怨与绕行推断的目标，是否应保留为目标而非仅作障碍记录？"),
 dict(target_type="goal", target_id="G005",
      message="10–15 分钟是成功标准还是硬性时间约束？原文在 success 描述中给出。"),
]

# ---------------- ledger ----------------
entries = []
for x in C:
    entries.append(dict(candidate_id=x["candidate_id"], disposition=x["disposition"],
                        final_goal_ids=x["final_goal_ids"], reason=x["entry_reason"]))

window_results = [dict(window_id=w["window_id"], status="processed", reason="") for w in WINDOWS]

checks = [
 dict(check_id="S1", evidence_candidates=[ev("DOC016:T025", "the main goals for using this web app is to stay up to date with business, politics and programming.")],
      candidate_ids=["C015"], final_goal_ids=["G001"], outcome="represented",
      reason="总体资讯更新与两个目的同句；已拆到 G001/G002/G003，另有 C005/C034 专门支撑。"),
 dict(check_id="S2", evidence_candidates=[ev("DOC016:T015", "I want to keep track of the market train of of the stocks of interest")],
      candidate_ids=["C005", "C006", "C007", "C008"], final_goal_ids=["G002"], outcome="represented",
      reason="市场趋势、政治关联、科技股与交易目的均归入 G002，未把示例固化为穷举清单。"),
 dict(check_id="S3", evidence_candidates=[ev("DOC016:T029", "read as much content and grasp as many articles as I can within a short period of time")],
      candidate_ids=["C017", "C018"], final_goal_ids=["G004", "G005"], outcome="represented",
      reason="复合句拆为快速大量获取（G004）与整合理解（G005），so that 关系进入 R3。"),
 dict(check_id="S4", evidence_candidates=[ev("DOC016:T037", "So I need to gather information in that article as well.")],
      candidate_ids=["C024", "C025", "C027"], final_goal_ids=["G005"], outcome="represented",
      reason="重复内容困扰与看图识别作为障碍/策略排除；回读相关旧文作为 G005 的手段合并。"),
 dict(check_id="S5", evidence_candidates=[ev("DOC016:T043", "There isn't really much that I can ask for.")],
      candidate_ids=["C030"], final_goal_ids=[], outcome="excluded",
      reason="对时间显示流程无进一步要求，属满意陈述；作为 G006 无改进诉求的反向核对。"),
 dict(check_id="S6", evidence_candidates=[ev("DOC016:T045", "the recommendation algorithm doesn't really give you the flexibility to say, Hey, I I don't like this type of news, but I do enjoy the news that is published by this media but related to other category.")],
      candidate_ids=["C031", "C032"], final_goal_ids=["G017"], outcome="represented",
      reason="抱怨中包含明确的主题级区分愿望；保留为 inferred 目标并列入问题。"),
 dict(check_id="S7", evidence_candidates=[ev("DOC016:T057", "Feedly can notify me in advance that this article requires you to have a subscription or sign into your premium account of that media")],
      candidate_ids=["C039", "C040", "C045"], final_goal_ids=["G010"], outcome="represented",
      reason="提前订阅提醒为目标；省去来回与纽约时报流程为收益/示例。"),
 dict(check_id="S8", evidence_candidates=[ev("DOC016:T059", "So I will lose the current progress of going down the list, and then knowing which article I have view, which article I haven't, and then I have to start from the top again.")],
      candidate_ids=["C041", "C042"], final_goal_ids=["G011"], outcome="represented",
      reason="无警告刷新与进度丢失构成 G011 的推断依据；无直接请求，已标 inferred 并提问。"),
 dict(check_id="S9", evidence_candidates=[ev("DOC016:T071", "I just never click on those you know. View article button")],
      candidate_ids=["C047", "C048", "C049"], final_goal_ids=["G012"], outcome="represented",
      reason="不点击已知收费媒体为目标；识别媒体集合与避免来回为目的/前提。"),
 dict(check_id="S10", evidence_candidates=[ev("DOC016:T077", "those code can basically only be understood by developers, but not by regular news readers.")],
      candidate_ids=["C050", "C051", "C052", "C053"], final_goal_ids=["G018"], outcome="represented",
      reason="状态码不可读为核心依据；目标限定为可理解提示，未虚构具体文案。"),
 dict(check_id="S11", evidence_candidates=[ev("DOC016:T081", "have a reading mode where, if I'm driving, it would just read through the list")],
      candidate_ids=["C054", "C055", "C056", "C063", "C064", "C065"], final_goal_ids=["G013", "G014"], outcome="represented",
      reason="朗读模式（G013）与多情境收听/利用时间（G014）分开；前者为方式（R8）。"),
 dict(check_id="S12", evidence_candidates=[ev("DOC016:T095", "I feel like the say, for later and read later option. You just need one of those.")],
      candidate_ids=["C066", "C067", "C068", "C069"], final_goal_ids=["G016"], outcome="represented",
      reason="合并保存入口为目标，混淆与偏好为理由；强度保留为个人意见。"),
 dict(check_id="S13", evidence_candidates=[ev("DOC016:T102", "being able to quickly browse as many new sources as you can")],
      candidate_ids=["C070", "C071"], final_goal_ids=["G004"], outcome="represented",
      reason="快速浏览多来源归入 G004；极简/抽象优点仅作背景，不升级为维持目标。"),
 dict(check_id="S14", evidence_candidates=[ev("DOC016:T105", "just simply be able to discuss the trending events with my Co. Worker when I get into work")],
      candidate_ids=["C072", "C073", "C074", "C075", "C076", "C077"], final_goal_ids=["G001", "G005", "G015"], outcome="represented",
      reason="成功标准拆为理解世界（G005）、跟上财经政治（G001）、与同事讨论（G015）。"),
 dict(check_id="S15", evidence_candidates=[ev("DOC016:T111", "We have pretty much covered in the day to day use")],
      candidate_ids=["C078"], final_goal_ids=[], outcome="excluded",
      reason="收尾陈述，无目标内容。"),
 dict(check_id="S16", evidence_candidates=[ev("DOC016:T019", "you can pretty much mark mark those newss as read, or hide those news, and the app is capable of adjusting according to your choices over time")],
      candidate_ids=["C009", "C010", "C011", "C012"], final_goal_ids=["G007", "G008"], outcome="represented",
      reason="read later 与 hide/mark read 分列 G007/G008；学习行为为现状、save to board 为功能描述，均排除。"),
 dict(check_id="S17", evidence_candidates=[ev("DOC016:T049", "the read later feature is mainly for technical articles related to programming.")],
      candidate_ids=["C033", "C034", "C035"], final_goal_ids=["G007", "G003"], outcome="represented",
      reason="技术文章细读归 G007；程序员行业更新归 G003。"),
 dict(check_id="S18", evidence_candidates=[ev("DOC016:T053", "Maybe by having different categories in the read. Later tab will be beneficial")],
      candidate_ids=["C036", "C037", "C038"], final_goal_ids=["G009"], outcome="represented",
      reason="分类提议为目标；favorites 与排序现状为功能描述，排除。"),
 dict(check_id="S19", evidence_candidates=[ev("DOC016:T009", "I use the web app to check my news. daily.")],
      candidate_ids=["C001", "C002"], final_goal_ids=["G001"], outcome="represented",
      reason="每日查新闻归 G001；留在应用内避开注册为手段/偏好，排除。"),
 dict(check_id="S20", evidence_candidates=[ev("DOC016:T031", "it will refresh, and load me another new batch of news.")],
      candidate_ids=["C020", "C021", "C022", "C023"], final_goal_ids=["G006", "G007"], outcome="represented",
      reason="发布时间判断归 G006；滚动与刷新为步骤排除；read later 点击归 G007。"),
]

spec = dict(
  document_id="DOC016",
  raw_candidates=[dict(candidate_id=x["candidate_id"], statement=x["statement"], actor=x["actor"],
                       modality=x["modality"], context=x["context"], origin=x["origin"],
                       pass_id="P1", evidence=x["evidence"]) for x in C],
  goals=G,
  review_questions=RQ,
  limitations=[
    "原文为英文访谈自动转写，含识别错误与编码异常（如 “1015Â min”、“market train”、“Ab track”）；引文保留原样，语义按上下文理解并已在相关 judgment 说明。",
    "单一受访者、单次访谈；未进行独立语义审查或人工接受。",
    "部分目标（G011/G017/G018）由抱怨或现状推断，替代形式与强度存在未决问题。",
  ],
  ledger=dict(
    model="unknown", temperature="unknown", budget="1 initial pass + <=2 repair rounds",
    usage="unknown", skill_revision="a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
    prompt_revision="task-prompt-v1", planned_passes=1,
    stop_reason="完成 P1 全部 58 个窗口的候选捕获、全篇指代/条件/例外校正及一次建模构建；无新增有据意图，按预算停止补查。",
    passes=[dict(pass_id="P1", kind="initial", context="isolated", status="completed",
                 window_results=window_results)],
    full_context_review=dict(status="completed",
      reason="回查全部 118 轮：核对 “the app/this web app” 均指 Feedly、问答范围（T016/T017、T028/T029、T098/T099、T102/T103 的确认）、条件继承（无时间深读、需订阅媒体、API 宕机）、让步/例外（T043 对时间显示无改进诉求、T073 总体满意、T095 个人意见）及相反证据（T043/T073/T101 的正面评价未推翻改进类目标）。"),
    entries=entries,
    source_checks=checks,
  ),
  decisions=dict(relations=REL, groups=GROUPS, questions=DQ, reassessments=[]),
)

# ---------------- validate quotes ----------------
errs = []
def check_quote(sid, q, where):
    if sid not in TURNS:
        errs.append(f"{where}: unknown source {sid}"); return
    n = TURNS[sid].count(q)
    if n == 0:
        errs.append(f"{where}: NOT FOUND {sid} :: {q[:80]}")
    elif n > 1:
        errs.append(f"{where}: AMBIGUOUS({n}) {sid} :: {q[:80]}")

for x in C:
    for e in x["evidence"]:
        check_quote(e["source_id"], e["quote"], x["candidate_id"])
for x in G:
    for e in x["evidence"]:
        check_quote(e["source_id"], e["quote"], x["candidate_id"])
for x in REL:
    for e in x["evidence_quotes"]:
        check_quote(e["source_id"], e["quote"], x["relation_id"])
for x in checks:
    for e in x["evidence_candidates"]:
        check_quote(e["source_id"], e["quote"], x["check_id"])

# validate coverage
cids = [x["candidate_id"] for x in C]
if len(cids) != len(set(cids)): errs.append("duplicate candidate ids")
ent = [e["candidate_id"] for e in entries]
if sorted(cids) != sorted(ent): errs.append("entries do not match candidates")
gids = {x["candidate_id"] for x in G}
for e in entries:
    for gid in e["final_goal_ids"]:
        if gid not in gids: errs.append(f"entry {e['candidate_id']} unknown goal {gid}")
for x in G:
    if not any(x["candidate_id"] in e["final_goal_ids"] for e in entries):
        errs.append(f"goal {x['candidate_id']} has no candidate source")
for rid in [r["relation_id"] for r in REL]:
    pass

print("candidates", len(C), "goals", len(G), "relations", len(REL), "groups", len(GROUPS))
print("windows", len(window_results), "entries", len(entries))
if errs:
    print("ERRORS:")
    for e in errs: print(" -", e)
    sys.exit(1)

with open(os.path.join(BASE, "spec.json"), "w", encoding="utf-8") as f:
    json.dump(spec, f, ensure_ascii=False, indent=2)
print("wrote spec.json")
