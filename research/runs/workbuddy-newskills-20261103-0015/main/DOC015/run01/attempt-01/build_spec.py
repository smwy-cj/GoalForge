import json
from pathlib import Path

A = Path(__file__).resolve().parent
src = json.loads((A / "source/DOC015.json").read_text(encoding="utf-8"))
TURNS = {t["source_id"]: t["text"] for t in src["turns"]}


def ev(sid, quote, role="basis"):
    assert quote in TURNS[sid], f"NOT FOUND {sid}: {quote!r}"
    assert TURNS[sid].count(quote) == 1, f"AMBIGUOUS {sid} x{TURNS[sid].count(quote)}: {quote!r}"
    return {"source_id": sid, "quote": quote, "role": role}


C = []


def cand(cid, statement, sid, quote, origin="explicit", context=None, modality="stated", role="basis"):
    C.append({"candidate_id": cid, "statement": statement, "actor": "Stakeholder",
              "modality": modality, "context": context or [], "origin": origin,
              "pass_id": "P1", "evidence": [ev(sid, quote, role)]})


cand("C001", "Act like an end user when consuming podcasts so that listeners get the right, best experience.",
     "DOC015:T005", "you kind of also have to act like an end user to give them the right experience. The best experience.",
     modality="have to (working principle)")
cand("C002", "Strategize and implement features that enhance the podcast experience for end users and creators.",
     "DOC015:T009", "my role involves, you know, strategizing and implementing features that enhance the podcast experience for the end users as well as the creators",
     modality="role description")
cand("C003", "Focus the work on personalization, accessibility and most of all community engagement.",
     "DOC015:T009", "focusing on stuff, like personalization, accessibility and may most of all community engagement",
     modality="role description")
cand("C004", "Get creators on board and work with cross-functional teams.",
     "DOC015:T009", "I try to get them on board and work with cross, cross, functional team",
     modality="try to")
cand("C005", "Define system requirements for the minimum features and functionalities the platform must have to meet user needs.",
     "DOC015:T011", "So basically outlining what features and functionalities our platform should have. At the bare minimum to meet the user needs.",
     modality="should / at the bare minimum")
cand("C006", "Gather input from stakeholders and creators into shared platform requirements.",
     "DOC015:T011", "So working with stakeholders creators and getting their input as well.",
     modality="stated responsibility")
cand("C007", "Keep backend systems effective and efficient so that personalized recommendations are supported.",
     "DOC015:T011", "ensuring our back end systems are effective and efficient. And which in turn helps and personalize recommendations and stuff.",
     modality="ensuring")
cand("C008", "Give users the right experience as soon as they log on by improving the recommendation system.",
     "DOC015:T017", "giving the users the right experience as soon as they log on to spotify is our main goal.",
     modality="main goal")
cand("C009", "Improve accessibility features in the platform.",
     "DOC015:T017", "improving accessibility features in our platform is of utmost importance to us.",
     modality="of utmost importance")
cand("C010", "Strengthen the overall community engagement among listeners.",
     "DOC015:T017", "just strengthening the overall community engagement among listeners.",
     modality="primary goal")
cand("C011", "Offer tools to creators so that they stay on the platform.",
     "DOC015:T017", "the tools that we can offer to the creators to stay on our platform.",
     modality="listed goal")
cand("C012", "Rank the goals with recommendations first, accessibility second, community engagement third and creator tools fourth.",
     "DOC015:T017", "the recommendations comes in at 1st followed by the accessibility. Then comes, you know, the community engagement, and the tools that we can offer to the creators to stay on our platform.",
     modality="explicit ranking")
cand("C013", "Develop an AI recommendation engine that understands users' themes and memories to deliver personalized content.",
     "DOC015:T019", "one of them is, you know, developing an AI recommendation engine. So we basically understand the themes and the memories of the users.",
     modality="one of several strategies")
cand("C014", "Let users input their interests openly through frequent feedback forms in order to tailor their experience.",
     "DOC015:T019", "also allowing users to input their interest openly by frequently giving them feedback forms to fill to tailor their experience.",
     modality="strategy")
cand("C015", "Support multiple languages and dialects to broaden reach beyond English speakers.",
     "DOC015:T019", "started supporting multiple languages and dialects as well.",
     modality="started doing (past 2-3 years)")
cand("C016", "Broaden the platform's reach because there are more non-English speakers in the world.",
     "DOC015:T019", "we just want to broaden our reach.",
     modality="want")
cand("C017", "Track user engagement, active-user growth and retention as the major metrics.",
     "DOC015:T021", "The major metrics like we focus on our user engagement, our growth in active users and our retention.",
     modality="focus")
cand("C018", "Provide transcriptions and closed captions for every podcast so that people with special needs can access content.",
     "DOC015:T023", "for each and every, podcast we provide transcriptions and closed captions.",
     modality="for each and every")
cand("C019", "Implement content moderation tools that detect and flag inappropriate content.",
     "DOC015:T023", "using machine requirements to detect and flag inappropriate content",
     modality="stated practice")
cand("C020", "Ensure the platform's high quality standards for podcasts.",
     "DOC015:T023", "So so we ensure our high quality standards",
     modality="ensure")
cand("C021", "Give creators content optimization suggestions and insights so that they can improve their podcasts.",
     "DOC015:T023", "we also offer content optimization suggestions. So we give creators some sort of insights, and that in turn helps improve their podcasts.",
     modality="offer")
cand("C022", "Scan podcasts with backend algorithms for prohibited content.",
     "DOC015:T025", "we have algorithms in our back end to scan for such prohibited content",
     modality="process step")
cand("C023", "Assess the audio quality and production standards of podcasts against the mark.",
     "DOC015:T025", "Basically ensuring the audio quality and the production standards are up to mark",
     modality="ensuring")
cand("C024", "Segregate podcasts by content category so that suggestions give users what they actually need.",
     "DOC015:T025", "we also segregate this podcast based on most of its content. In terms of which category it belongs to which in turn helps the you know, giving the users what they actually need.",
     modality="process step")
cand("C025", "Take user feedback reviews and ratings into account in the quality process.",
     "DOC015:T025", "And we also take user feedback reviews. So considering what the people, what they listen to the ratings that they give.",
     modality="process step")
cand("C026", "Provide an ad-free experience to users who pay a monthly or yearly premium.",
     "DOC015:T027", "we provide users with ad free experience, provided they pay a certain amount to us on a monthly or a yearly basis.",
     modality="provided they pay")
cand("C027", "Show users targeted advertising relevant to what suits them, minimizing disruption.",
     "DOC015:T027", "we also implement targeted targeted advertising. So we show the users relevant ad according to what suits them minimizing disruption.",
     modality="stated practice")
cand("C028", "Balance ad load so that frequency and placement do not distract or detract from the user experience.",
     "DOC015:T027", "we ensure that the frequency and the placement of ads does not at the end of the day distract, or rather detract the user from his or her experience.",
     modality="ensure")
cand("C029", "Minimize ads for new users so that they are encouraged to explore content.",
     "DOC015:T029", "for new users, what we do is we try and minimize ads. So this encourages exploration.",
     modality="try")
cand("C030", "Give new users introductory offers such as a free trial of two to three months.",
     "DOC015:T029", "We also try and give new users introductory offers, such as free trial of 2 to 3 months",
     modality="try")
cand("C031", "Offer premium users exclusive content such as behind-the-scenes material and early access to episodes.",
     "DOC015:T029", "we also offer sometimes exclusive contents for our premium users. Which can include some you know, behind the scenes stuff, or early access to episodes.",
     modality="sometimes")
cand("C032", "Recommend content to long-term listeners based on their listening history.",
     "DOC015:T029", "and for a long time listeners. We offer customized recommendation based on their listening history.",
     modality="stated practice")
cand("C033", "Use semantic memory and users' listening preferences in the AI recommendation engine to match them with similar content.",
     "DOC015:T031", "utilizing kind of the semantic memory and you know what sort of podcast users most like to listen to to match them with similar preferences.",
     modality="stated action")
cand("C034", "Let users set their interests through preference settings throughout their journey.",
     "DOC015:T031", "So we allow users to set their interests as well. Throughout their journey.",
     modality="allow")
cand("C035", "Leverage social sharing to enhance recommendations based on content shared with friends or family.",
     "DOC015:T031", "we try and leverage our social sharing. So we try and integrate a social media of to basically enhance recommendations based on the contents that people are sharing with their friends or family.",
     modality="try")
cand("C036", "Ask users periodically whether they enjoyed a podcast and what else they are interested in.",
     "DOC015:T033", "a question about whether did you enjoy this podcast? Or what other stuff are you interested to listen in?",
     modality="every once in a while")
cand("C037", "Diversify recommendations with fresh and new content every time users log on so that they do not get bored.",
     "DOC015:T033", "we try and diversify this way by offering them fresh and new content every time they log on.",
     modality="try")
cand("C038", "Let anyone create playlists that others can like and save, bringing communities of users together.",
     "DOC015:T037", "anyone and everyone can create their own playlists and people can like and even save that playlist for a matter of fact.",
     modality="started feature")
cand("C039", "Create theme-based groups and forums for podcast communities.",
     "DOC015:T037", "we also try and create a theme based groups and forums.",
     modality="try")
cand("C040", "Host live podcast sessions and Q&A with creators.",
     "DOC015:T037", "we also started recently hosting live events. So offering live podcast sessions and QA, with creators.",
     modality="recently started")
cand("C041", "Add share and rate buttons to podcasts so that users can see how others feel about a podcast.",
     "DOC015:T037", "we'll have a share button or a rate button, for example. And so this kind of tells users who are currently looking at that podcast about how others feel about it",
     modality="for example")
cand("C042", "Onboard new creators with attractive deals so that a limited number of creators cannot hold a monopoly.",
     "DOC015:T039", "we bought over 2,000 new creators on our platform, offering them great deals which other platforms would not offer them",
     modality="past action / ongoing intent")
cand("C043", "Give users something more unique than what they explicitly ask for.",
     "DOC015:T039", "They also get something more unique.",
     modality="stated aim")
cand("C044", "Offer users open-ended questions and refreshing content to avoid saturation.",
     "DOC015:T039", "by offering users open ended questions every now and then, and giving them something refreshing to watch is. you know how we try and avoid saturation.",
     modality="try")
cand("C045", "Place ads usually at the start or at the end of podcasts.",
     "DOC015:T041", "we place ads usually just at the start or just at the end of podcasts.",
     modality="usually")
cand("C046", "Target advertising to give users something that might be useful to them.",
     "DOC015:T041", "It is basically targeting the advertising, you know, giving the users something that might be useful to them at 1 point or another.",
     modality="stated practice")
cand("C047", "Be transparent about sponsored content and advertisements through clear labeling to maintain user trust.",
     "DOC015:T041", "this clear labeling helps us maintain the trust between users and the platform.",
     modality="stated practice")
cand("C048", "Bring people from multiple ethnic backgrounds and varying languages onto the podcast platform.",
     "DOC015:T043", "bringing on people from multiple ethnic backgrounds. And you know, varying languages onto our podcast while we just focused majorly on the English speaking audience.",
     modality="wish we did sooner")
cand("C049", "Let users navigate Spotify via voice or keyboard.",
     "DOC015:T043", "allowing the users to navigate, spotify via voice or via their keyboards.",
     modality="recently started")
cand("C050", "Keep app performance consistent across all devices.",
     "DOC015:T043", "we try and ensure the apps. Performance is consistent throughout all the devices.",
     modality="try")
cand("C051", "Avoid processing such huge amounts of data that latency and loading times ruin the user experience.",
     "DOC015:T043", "We really don't wanna process such huge amounts of data that it kind of ruins the user experience because of the low, latent high latency",
     modality="don't wanna")
cand("C052", "Keep the mobile and web code bases separate because phones have limited memory and RAM.",
     "DOC015:T045", "we had to sort of branch out and keep the 2 entities separate the mobile sort of code base and our web Ui code base.",
     modality="had to")
cand("C053", "Optimize algorithms to become more efficient without sacrificing functionality.",
     "DOC015:T045", "our objective is to optimize our algorithms, such that you know, basically, we don't want to sacrifice our functionality and get more efficient day by day.",
     modality="objective")
cand("C054", "Release regular updates that add new features, such as a sleep timer.",
     "DOC015:T045", "we also offer a very regular rollouts, if you've noticed. So over the course of 2 months, we, you know, have some or the other update where we implement a new feature.",
     modality="stated practice")
cand("C055", "Invest in infrastructure and software/data science teams, hiring from top colleges, so that developers stay happy.",
     "DOC015:T045", "we invest a lot on our infrastructure. And our software and data science teams, we regularly hire them from top colleges and ensure that our developers are also happy and content at the end of the day.",
     modality="stated practice")
cand("C056", "Minimize clicks in the UI, including by integrating the search bar directly, for a cleaner interface.",
     "DOC015:T047", "we are trying to minimize our click so for example, to reach to a podcast earlier, a person had to click a search button.",
     modality="trying to")
cand("C057", "Improve sharing options so that users can send podcasts through Instagram or WhatsApp with pictorial representation.",
     "DOC015:T047", "users can directly just send Instagram or Whatsapp messages onto their respective groups about whatever they like.",
     modality="stated improvement")
cand("C058", "Offer daily mixes of podcasts that are new to users and that they are expected to like.",
     "DOC015:T047", "we give users, these sort of daily mixes which are kind of podcast that are new to them and that we think that they like listening to.",
     modality="stated feature")
cand("C059", "Improve accessibility through voice commands and keyboard navigation.",
     "DOC015:T047", "voice commands are a big thing now and navigating around with the keyboard",
     modality="stated direction")
cand("C060", "Keep podcast recommendations subtle and close to existing interests, with exploration that does not deviate too much.",
     "DOC015:T049", "we have to be a whole lot subtler with it, I think. Kind of give them more avenues like I said previously to explore, but that the ones that do not deviate too much.",
     modality="have to")
cand("C061", "Keep the recommendation systems as the main focus while not compromising UI/UX and navigation.",
     "DOC015:T053", "while our main focus is on the recommendation systems at the moment.",
     modality="main focus")
cand("C062", "Avoid compromising UI/UX, navigation experience or small details while prioritizing recommendations.",
     "DOC015:T053", "We really don't want to compromise on the Ui ux, for example, or you know, our oh, basically, navigation experience, or the small little things out there.",
     modality="don't want to")

# ---------------- goals ----------------
G = []


def goal(gid, statement, context, sid_quotes, origin, rationale, parts=None, inference=None):
    G.append({"candidate_id": gid, "statement": statement, "actor": "Stakeholder",
              "context": context, "origin": origin, "inference": inference,
              "evidence": [ev(s, q) for s, q in sid_quotes],
              "judgment": {"label": "direct", "rationale": rationale,
                           "supported_parts": parts or [], "unsupported_parts": [],
                           "assumptions": [], "reasoning_steps": []}})


goal("G001", "Define shared system requirements for the minimum features and functionalities needed to meet user needs, with input from stakeholders and creators.",
     ["aims to make the platform the best in the market for users and creators"],
     [("DOC015:T011", "So basically outlining what features and functionalities our platform should have. At the bare minimum to meet the user needs."),
      ("DOC015:T011", "So working with stakeholders creators and getting their input as well.")],
     "explicit",
     "T011 明说勾勒平台应有的功能并 'at the bare minimum to meet the user needs'，同轮说明与 stakeholders/creators 协作获取输入；最低范围与已选协作方式均保留。",
     ["minimum features and functionalities to meet user needs", "input from stakeholders and creators"])

goal("G002", "Keep backend systems effective and efficient so that personalized recommendations are supported.",
     [],
     [("DOC015:T011", "ensuring our back end systems are effective and efficient. And which in turn helps and personalize recommendations and stuff.")],
     "explicit",
     "T011 明说确保后端系统 'effective and efficient'，并明确其结果 'helps and personalize recommendations'；主体与目的直接支持。",
     ["backend systems effective and efficient", "supports personalized recommendations"])

goal("G003", "Improve the recommendation system so that users get the right experience as soon as they log on.",
     ["ranked first among the platform's podcast goals", "must not compromise UI/UX or navigation experience"],
     [("DOC015:T017", "giving the users the right experience as soon as they log on to spotify is our main goal."),
      ("DOC015:T053", "while our main focus is on the recommendation systems at the moment.")],
     "explicit",
     "T017 把 'giving the users the right experience as soon as they log on' 称为 main goal；T053 重申推荐系统是当前主要焦点。登录时点与 'right experience' 的范围一致。",
     ["users get the right experience as soon as they log on", "recommendation system is the current main focus"])

goal("G004", "Improve accessibility features across the podcast platform.",
     ["ranked second; described as of utmost importance"],
     [("DOC015:T017", "improving accessibility features in our platform is of utmost importance to us.")],
     "explicit",
     "T017 明说改进平台的 accessibility features 是 'of utmost importance'；强度与对象一致，未擅自限定具体功能。",
     ["improving accessibility features", "of utmost importance"])

goal("G005", "Strengthen the overall community engagement among listeners.",
     ["ranked third"],
     [("DOC015:T017", "just strengthening the overall community engagement among listeners.")],
     "explicit",
     "T017 明说 'strengthening the overall community engagement among listeners'；对象限于 listeners，未扩到创作者。",
     ["overall community engagement", "among listeners"])

goal("G006", "Offer tools to creators so that they stay on the Spotify platform.",
     ["ranked fourth"],
     [("DOC015:T017", "the tools that we can offer to the creators to stay on our platform.")],
     "explicit",
     "T017 把 'the tools that we can offer to the creators to stay on our platform' 列为目标；工具内容原文未细化，目标保持该概括程度。",
     ["tools offered to creators", "creators stay on the platform"])

goal("G007", "Develop an AI-driven recommendation engine that uses users' themes, memories and listening histories to deliver personalized content.",
     [],
     [("DOC015:T019", "one of them is, you know, developing an AI recommendation engine. So we basically understand the themes and the memories of the users."),
      ("DOC015:T031", "utilizing kind of the semantic memory and you know what sort of podcast users most like to listen to to match them with similar preferences.")],
     "explicit",
     "T019 明说开发 AI 推荐引擎并理解用户 themes/memories；T031 补充 semantic memory 与偏好匹配。手段与结果均为原文所述。",
     ["AI recommendation engine", "semantic memory and listening preferences", "personalized content"])

goal("G008", "Let users state and refine their interests through feedback forms, preference settings and periodic questions about what they enjoy.",
     [],
     [("DOC015:T019", "also allowing users to input their interest openly by frequently giving them feedback forms to fill to tailor their experience."),
      ("DOC015:T031", "So we allow users to set their interests as well. Throughout their journey."),
      ("DOC015:T033", "a question about whether did you enjoy this podcast? Or what other stuff are you interested to listen in?")],
     "explicit",
     "T019 的反馈表、T031 的偏好设置与 T033 的定期提问分别明说；三者是同一核心动作（让用户表达兴趣）的不同渠道，合并保留各渠道。",
     ["feedback forms", "preference settings throughout the journey", "periodic questions about enjoyment and interests"])

goal("G009", "Keep recommendations fresh and diverse, including content beyond what users explicitly ask for, so that users do not get bored or the catalog feels saturated.",
     ["every time users log on", "to avoid saturation"],
     [("DOC015:T033", "we try and diversify this way by offering them fresh and new content every time they log on."),
      ("DOC015:T039", "They also get something more unique.")],
     "explicit",
     "T033 明说用 fresh and new content 来 diversify 并避免用户只看算法投喂；T039 补充 'something more unique' 与避免 saturation。范围限于推荐内容的新鲜与多样。",
     ["fresh and new content every time users log on", "something more unique than explicitly requested", "avoid boredom and saturation"])

goal("G010", "Leverage social sharing so that recommendations reflect content users share with friends and family.",
     [],
     [("DOC015:T031", "we try and leverage our social sharing. So we try and integrate a social media of to basically enhance recommendations based on the contents that people are sharing with their friends or family.")],
     "explicit",
     "T031 明说 leverage social sharing 并根据亲友分享的内容 enhance recommendations；主体与目的直接。",
     ["social sharing", "recommendations enhanced by shared content"])

goal("G011", "Support multiple languages and dialects so that the platform reaches non-English speakers.",
     ["started in the past two to three years"],
     [("DOC015:T019", "started supporting multiple languages and dialects as well."),
      ("DOC015:T019", "we just want to broaden our reach.")],
     "explicit",
     "T019 明说过去 2-3 年开始支持多语言/方言，理由是 non-English speakers 更多并要 broaden reach；T043 也把多语言列入无障碍措施。",
     ["multiple languages and dialects", "reach non-English speakers"])

goal("G012", "Provide transcriptions and closed captions for every podcast so that people with special needs can access and enjoy the content.",
     ["for each and every podcast"],
     [("DOC015:T023", "for each and every, podcast we provide transcriptions and closed captions."),
      ("DOC015:T023", "this in turn, helps people with special needs also to get a hold of our content")],
     "explicit",
     "T023 明说 'for each and every, podcast' 提供 transcriptions and closed captions，并说明帮助 special needs 用户获取内容；全称范围与受益对象保留。",
     ["transcriptions and closed captions for every podcast", "access for people with special needs"])

goal("G013", "Screen every podcast automatically with backend algorithms to detect and flag prohibited content.",
     [],
     [("DOC015:T025", "we have algorithms in our back end to scan for such prohibited content"),
      ("DOC015:T023", "using machine requirements to detect and flag inappropriate content")],
     "explicit",
     "T025 明说后端算法扫描 prohibited content；T023 的内容审核工具同样指向 detect and flag inappropriate content。'every podcast' 来自流程首步。",
     ["backend algorithms scan for prohibited content", "detect and flag inappropriate content"])

goal("G014", "Assess each podcast's audio quality and production standards against the mark.",
     [],
     [("DOC015:T025", "Basically ensuring the audio quality and the production standards are up to mark")],
     "explicit",
     "T025 明说评估播客质量、确保 audio quality 与 production standards 'up to mark'；'up to mark' 未擅自量化。",
     ["audio quality", "production standards up to mark"])

goal("G015", "Categorize podcasts by content category so that users receive suggestions for what they actually need.",
     [],
     [("DOC015:T025", "we also segregate this podcast based on most of its content. In terms of which category it belongs to which in turn helps the you know, giving the users what they actually need.")],
     "explicit",
     "T025 明说按内容类别 segregate podcasts，并说明这有助于在 suggestions 中给用户真正需要的内容。",
     ["segregate podcasts by content category", "suggestions match user needs"])

goal("G016", "Take user ratings and reviews into account when evaluating podcast quality.",
     [],
     [("DOC015:T025", "And we also take user feedback reviews. So considering what the people, what they listen to the ratings that they give.")],
     "explicit",
     "T025 明说把 user feedback reviews 与 ratings 纳入流程；目标是纳入评价，而非另设评分阈值。",
     ["user feedback reviews", "ratings considered"])

goal("G017", "Ensure podcasts meet the platform's high quality standards.",
     ["applied through a strict process pipeline"],
     [("DOC015:T023", "So so we ensure our high quality standards"),
      ("DOC015:T025", "So we have a very strict sort of process pipeline that we follow.")],
     "explicit",
     "T023 明说 'we ensure our high quality standards'，T025 说明其严格流程；父目标保持原文的概括层级，具体标准由子目标承接。",
     ["high quality standards ensured", "strict process pipeline"])

goal("G018", "Give creators content optimization suggestions and insights so that they can improve their podcasts.",
     [],
     [("DOC015:T023", "we also offer content optimization suggestions. So we give creators some sort of insights, and that in turn helps improve their podcasts.")],
     "explicit",
     "T023 明说向创作者提供 content optimization suggestions/insights，并 'helps improve their podcasts'；主体为 creators。",
     ["content optimization suggestions", "insights for creators", "improve their podcasts"])

goal("G019", "Offer a premium subscription that gives users an ad-free experience for a monthly or yearly fee.",
     ["users pay a certain amount monthly or yearly"],
     [("DOC015:T027", "we provide users with ad free experience, provided they pay a certain amount to us on a monthly or a yearly basis.")],
     "explicit",
     "T027 明说提供 ad free experience，条件是按月/按年付费；付费方式与结果均保留。",
     ["ad-free experience", "monthly or yearly payment"])

goal("G020", "Target advertising to relevant users so that ads are less disruptive.",
     [],
     [("DOC015:T027", "we also implement targeted targeted advertising. So we show the users relevant ad according to what suits them minimizing disruption."),
      ("DOC015:T041", "It is basically targeting the advertising, you know, giving the users something that might be useful to them at 1 point or another.")],
     "explicit",
     "T027 明说 targeted advertising 并按适合用户的内容投放以 minimizing disruption；T041 再次把 targeting 作为减少广告反感的办法。",
     ["targeted advertising", "relevant ads", "minimize disruption"])

goal("G021", "Balance ad frequency and placement—usually at the start or end of podcasts—so that ads do not distract or detract from the listening experience.",
     ["usually placed at the start or end of podcasts"],
     [("DOC015:T027", "we ensure that the frequency and the placement of ads does not at the end of the day distract, or rather detract the user from his or her experience."),
      ("DOC015:T041", "we place ads usually just at the start or just at the end of podcasts.")],
     "explicit",
     "T027 明说平衡 ad load 以确保频率与位置不 distract/detract 体验；T041 给出通常放在开头或结尾的做法，'usually' 的强度保留。",
     ["balance ad frequency and placement", "ads do not detract from the experience"])

goal("G022", "Label sponsored content and advertisements clearly so that trust between users and the platform is maintained.",
     [],
     [("DOC015:T041", "this clear labeling helps us maintain the trust between users and the platform.")],
     "explicit",
     "T041 明说对 sponsored contents 与 advertisements 保持透明并以 clear labeling 维持信任；对象与结果一致。",
     ["clear labeling", "maintain trust"])

goal("G023", "Minimize ads for new users to encourage exploration of content.",
     ["for new users"],
     [("DOC015:T029", "for new users, what we do is we try and minimize ads. So this encourages exploration.")],
     "explicit",
     "T029 明说对新用户 minimize ads，理由是 'encourages exploration'；new users 的情境限定保留。",
     ["minimize ads for new users", "encourage exploration"])

goal("G024", "Give new users introductory offers such as a free trial of two to three months.",
     ["for new users"],
     [("DOC015:T029", "We also try and give new users introductory offers, such as free trial of 2 to 3 months")],
     "explicit",
     "T029 明说给新用户 introductory offers，如 2-3 个月免费试用；对象与数量保留。",
     ["introductory offers", "two to three month free trial"])

goal("G025", "Offer premium users exclusive content such as behind-the-scenes material and early access to episodes.",
     ["sometimes; for premium users"],
     [("DOC015:T029", "we also offer sometimes exclusive contents for our premium users. Which can include some you know, behind the scenes stuff, or early access to episodes.")],
     "explicit",
     "T029 明说为 premium users 提供 exclusive contents，包括 behind the scenes 与 early access；'sometimes' 的强度保留。",
     ["exclusive content for premium users", "behind-the-scenes material", "early access to episodes"])

goal("G026", "Enable anyone to create playlists that others can like and save, so that communities of users are brought together.",
     [],
     [("DOC015:T037", "anyone and everyone can create their own playlists and people can like and even save that playlist for a matter of fact."),
      ("DOC015:T037", "this also really helps try and bring communities together, communities of users.")],
     "explicit",
     "T037 明说任何人都能创建 playlist、他人可 like/save，并 'helps bring communities together'；主体与结果一致。",
     ["anyone can create playlists", "others can like and save", "bring communities together"])

goal("G027", "Create theme-based groups and forums for podcast communities.",
     [],
     [("DOC015:T037", "we also try and create a theme based groups and forums.")],
     "explicit",
     "T037 明说创建 theme based groups and forums；原文未说明治理方式，目标不扩展。",
     ["theme-based groups and forums"])

goal("G028", "Host live podcast sessions and Q&A with creators.",
     ["recently started"],
     [("DOC015:T037", "we also started recently hosting live events. So offering live podcast sessions and QA, with creators.")],
     "explicit",
     "T037 明说开始 hosting live events，提供 live podcast sessions 与 QA with creators；'recently started' 的时间限定保留。",
     ["live events", "live podcast sessions and Q&A with creators"])

goal("G029", "Add share and rate buttons to podcasts so that users can see how others feel about a podcast.",
     [],
     [("DOC015:T037", "we'll have a share button or a rate button, for example. And so this kind of tells users who are currently looking at that podcast about how others feel about it")],
     "explicit",
     "T037 明说在播客内设置 share/rate button，作用是让用户看到他人感受；功能与直接结果一致。",
     ["share and rate buttons", "users see how others feel"])

goal("G030", "Onboard new creators with attractive deals so that a limited number of creators cannot hold a monopoly over the platform.",
     [],
     [("DOC015:T039", "we bought over 2,000 new creators on our platform, offering them great deals which other platforms would not offer them")],
     "explicit",
     "T039 明说上月引入 2,000+ 新创作者并给优惠，目的是避免平台被少数创作者限制或垄断；目的与手段均在原文。",
     ["onboard new creators with deals", "avoid a limited-creator monopoly"])

goal("G031", "Enable users to navigate Spotify by voice and keyboard so that the platform is accessible.",
     ["recently started after being a technical limitation"],
     [("DOC015:T043", "allowing the users to navigate, spotify via voice or via their keyboards."),
      ("DOC015:T047", "voice commands are a big thing now and navigating around with the keyboard")],
     "explicit",
     "T043 明说支持 voice/keyboard 导航作为 accessibility 措施；T047 再次确认 voice commands 与键盘导航是改进方向。",
     ["voice navigation", "keyboard navigation", "accessibility"])

goal("G032", "Keep app behavior and performance consistent across devices such as iPad, Samsung and Apple phones.",
     ["iPad, Samsung phones and Apple phones"],
     [("DOC015:T043", "we try and ensure the apps. Performance is consistent throughout all the devices.")],
     "explicit",
     "T043 明说 'we try and ensure the apps. Performance is consistent throughout all the devices' 并列举设备；'try' 的强度保留。",
     ["consistent performance across all devices"])

goal("G033", "Optimize recommendation algorithms to be more efficient without sacrificing functionality, so that high latency and low loading times do not ruin the user experience.",
     [],
     [("DOC015:T045", "our objective is to optimize our algorithms, such that you know, basically, we don't want to sacrifice our functionality and get more efficient day by day."),
      ("DOC015:T043", "We really don't wanna process such huge amounts of data that it kind of ruins the user experience because of the low, latent high latency")],
     "explicit",
     "T045 明说目标是优化算法、不牺牲功能且更高效；T043 说明不愿因处理巨量数据导致高延迟与加载慢而破坏体验。对象为算法与数据处理效率。",
     ["optimize algorithms", "do not sacrifice functionality", "avoid latency and slow loading"])

goal("G034", "Keep the mobile and web code bases separate so that each fits the memory and RAM limits of its environment.",
     ["phones have less memory and RAM than laptops"],
     [("DOC015:T045", "we had to sort of branch out and keep the 2 entities separate the mobile sort of code base and our web Ui code base.")],
     "explicit",
     "T045 明说因手机内存/RAM 有限而把 mobile 与 web 代码库分开；这是已选定的架构约束，目标以维持该分离表述。",
     ["separate mobile and web code bases", "fit device memory and RAM limits"])

goal("G035", "Minimize clicks in the UI, including by integrating the search bar directly, so that the interface is cleaner and smoother.",
     ["search bar integrated directly in the UX"],
     [("DOC015:T047", "we are trying to minimize our click so for example, to reach to a podcast earlier, a person had to click a search button."),
      ("DOC015:T047", "Now, we've just integrated the search bar directly in our ux, which, looks a whole lot cleaner.")],
     "explicit",
     "T047 明说 'trying to minimize our click'，并以直接集成搜索栏为例；示例作为已选方式保留在 context。",
     ["minimize clicks", "search bar integrated directly", "cleaner interface"])

goal("G036", "Improve sharing options so that users can send podcasts directly through Instagram or WhatsApp with pictorial representation.",
     [],
     [("DOC015:T047", "users can directly just send Instagram or Whatsapp messages onto their respective groups about whatever they like."),
      ("DOC015:T047", "The Pictorial represents representation as well of the particular of the particular podcast that they're listening to")],
     "explicit",
     "T047 明说改进 sharing options，用户可直接发 Instagram/WhatsApp 并带图片表示；渠道与结果一致。",
     ["direct sharing via Instagram or WhatsApp", "pictorial representation of the podcast"])

goal("G037", "Keep podcast recommendations subtle and close to users' established interests, offering exploration avenues that do not deviate too much.",
     ["podcast differs from music, where a random genre can be tried"],
     [("DOC015:T049", "we have to be a whole lot subtler with it, I think. Kind of give them more avenues like I said previously to explore, but that the ones that do not deviate too much.")],
     "explicit",
     "T049 明说播客推荐必须 'a whole lot subtler'，给探索途径但 'do not deviate too much'；与音乐的对比是条件，不另立目标。",
     ["subtle recommendations", "exploration that does not deviate too much"])

goal("G038", "Broaden the podcast listener base, tracked through user engagement, active user growth and retention.",
     ["metrics: user engagement, growth in active users and retention"],
     [("DOC015:T019", "we just want to broaden our reach."),
      ("DOC015:T021", "The major metrics like we focus on our user engagement, our growth in active users and our retention.")],
     "explicit",
     "T018 询问扩大 listener base 的策略，受访者以 'broaden our reach' 回应；T021 给出 engagement、active user growth、retention 三项指标。问题范围与指标均保留。",
     ["broaden reach", "engagement, active-user growth and retention metrics"])

goal("G039", "Invest in infrastructure and in software and data science teams, including hiring from top colleges, so that developers remain happy and content.",
     ["ongoing investment"],
     [("DOC015:T045", "we invest a lot on our infrastructure. And our software and data science teams, we regularly hire them from top colleges and ensure that our developers are also happy and content at the end of the day.")],
     "explicit",
     "T045 明说大量投入基础设施与 software/data science 团队、从 top colleges 招聘，并确保 developers 'happy and content'；投入与留人结果一致。",
     ["invest in infrastructure", "hire software and data science teams from top colleges", "developers happy and content"])

# ---------------- ledger ----------------
DISP = {
    "C001": ("exclude", [], "表达'像终端用户一样使用产品'的工作原则，未给出可独立验收的对象或结果；其体验目的已由 G003/G004 等具体目标承接。"),
    "C002": ("exclude", [], "角色概述（通过功能提升用户与创作者的播客体验），是后续具体目标的概括；另建节点会成为无独立验收内容的泛化根目标。"),
    "C003": ("exclude", [], "与 G003/G004/G005 同义的关注领域摘要，重复已有目标；不因再次强调另建节点。"),
    "C004": ("exclude", [], "角色活动（争取创作者支持、跨职能协作），未说明具体结果；要求协作获取输入的部分已并入 G001。"),
    "C005": ("keep", ["G001"], "系统需求定义的核心动作，保留最低范围与用户需求目的。"),
    "C006": ("merge", ["G001"], "与 C005 同属'定义共享需求'，此处是已选的协作方式；作为 G001 的输入渠道合并，不另建节点。"),
    "C007": ("keep", ["G002"], "后端效率及其支持个性化的目的独立成目标。"),
    "C008": ("keep", ["G003"], "推荐系统与登录时正确体验是首要目标的核心表述。"),
    "C009": ("keep", ["G004"], "无障碍改进为独立优先目标。"),
    "C010": ("keep", ["G005"], "社区参与为独立优先目标。"),
    "C011": ("keep", ["G006"], "创作者工具与留存在平台为独立目标。"),
    "C012": ("split", ["G003", "G004", "G005", "G006"], "排名信息不单独成目标，分别作为四个优先目标的优先级条件；四项目标各有独立依据。"),
    "C013": ("keep", ["G007"], "AI 推荐引擎及主题/记忆理解构成推荐手段目标。"),
    "C014": ("keep", ["G008"], "反馈表收集兴趣是用户输入目标的主要渠道。"),
    "C015": ("keep", ["G011"], "多语言/方言支持独立成目标。"),
    "C016": ("keep", ["G038"], "扩大触达是听众增长目标的核心结果表述。"),
    "C017": ("merge", ["G038"], "三项指标是 G038 的度量限定，不另建目标。"),
    "C018": ("keep", ["G012"], "逐播客提供字幕/转写为独立可验收目标。"),
    "C019": ("merge", ["G013"], "与 C022 同为违禁内容筛查，C022 更完整（后端算法 + 扫描），合并保留筛查动作。"),
    "C020": ("keep", ["G017"], "高质量标准是父目标表述，独立保留。"),
    "C021": ("keep", ["G018"], "面向创作者的内容优化建议独立成目标。"),
    "C022": ("merge", ["G013"], "流程首步的算法扫描，与 C019 合并为 G013。"),
    "C023": ("keep", ["G014"], "音频与制作标准评估为独立质量子目标。"),
    "C024": ("keep", ["G015"], "按内容分类并服务推荐结果是独立动作。"),
    "C025": ("keep", ["G016"], "把用户评分/评论纳入质量评价为独立动作。"),
    "C026": ("keep", ["G019"], "付费免广告是独立的产品/营收目标。"),
    "C027": ("keep", ["G020"], "定向广告独立成目标。"),
    "C028": ("keep", ["G021"], "广告频率与位置平衡独立成目标。"),
    "C029": ("keep", ["G023"], "面向新用户的减广告策略独立成目标。"),
    "C030": ("keep", ["G024"], "新用户试用优惠独立成目标。"),
    "C031": ("keep", ["G025"], "付费用户专属内容独立成目标。"),
    "C032": ("merge", ["G007"], "按收听历史定制推荐是 G007 历史/偏好个性化在长期用户上的应用，同核心动作，不另建重复节点。"),
    "C033": ("merge", ["G007"], "语义记忆与偏好匹配是 G007 的同一手段，合并保留。"),
    "C034": ("merge", ["G008"], "偏好设置是 G008 用户输入目标的一个渠道。"),
    "C035": ("keep", ["G010"], "利用社交分享增强推荐独立成目标。"),
    "C036": ("merge", ["G008"], "定期提问是 G008 的反馈渠道之一。"),
    "C037": ("keep", ["G009"], "以新鲜内容实现多样化是独立目标。"),
    "C038": ("keep", ["G026"], "用户创建/点赞/收藏歌单独立成目标。"),
    "C039": ("keep", ["G027"], "主题群组与论坛独立成目标。"),
    "C040": ("keep", ["G028"], "直播与创作者问答独立成目标。"),
    "C041": ("keep", ["G029"], "分享/评分按钮及社会证明结果独立成目标。"),
    "C042": ("keep", ["G030"], "以优惠引入新创作者、避免垄断独立成目标。"),
    "C043": ("merge", ["G009"], "'更独特'是 G009 多样化/超出明确请求的同一结果，合并。"),
    "C044": ("merge", ["G009"], "开放式提问与刷新内容服务于同一避免饱和目标，合并。"),
    "C045": ("merge", ["G021"], "广告置于开头/结尾是 G021 位置平衡的具体做法。"),
    "C046": ("merge", ["G020"], "把定向广告作为减少反感的办法，与 G020 同义。"),
    "C047": ("keep", ["G022"], "明确标注赞助内容以维持信任独立成目标。"),
    "C048": ("merge", ["G011"], "引入多族裔/多语言人群是 G011 多语言支持的范围说明，合并。"),
    "C049": ("merge", ["G031"], "语音/键盘导航是 G031 的核心动作；T043 与 T047 同义。"),
    "C050": ("keep", ["G032"], "跨设备性能一致独立成目标。"),
    "C051": ("merge", ["G033"], "避免高延迟/加载慢是 G033 效率目标的结果限定。"),
    "C052": ("keep", ["G034"], "移动与网页代码库分离是已选架构目标。"),
    "C053": ("merge", ["G033"], "算法优化与不牺牲功能是 G033 的核心动作。"),
    "C054": ("exclude", [], "描述既有发布节奏并以 sleep timer 举例；示例不另建固定业务目标，原文也未提出新的可验收结果。"),
    "C055": ("keep", ["G039"], "基础设施与团队投入、开发者满意度独立成目标。"),
    "C056": ("keep", ["G035"], "减少点击与集成搜索栏独立成目标。"),
    "C057": ("keep", ["G036"], "改进分享渠道独立成目标。"),
    "C058": ("merge", ["G009"], "每日 mix 是 G009 新鲜内容的具体投放形式，合并。"),
    "C059": ("merge", ["G031"], "语音命令/键盘导航的无障碍改进与 G031 同义。"),
    "C060": ("keep", ["G037"], "播客推荐需subtle且不偏离太远独立成目标。"),
    "C061": ("merge", ["G003"], "推荐系统为主要焦点是 G003 的优先级说明，合并。"),
    "C062": ("merge", ["G003"], "不牺牲 UI/UX/导航是 G003 的并列约束，写入其 context，不另建泛化节点。"),
}

entries = [{"candidate_id": c["candidate_id"], "disposition": DISP[c["candidate_id"]][0],
            "final_goal_ids": DISP[c["candidate_id"]][1], "reason": DISP[c["candidate_id"]][2]} for c in C]

checks = [
    ("S1", [("DOC015:T017", "the recommendations comes in at 1st followed by the accessibility. Then comes, you know, the community engagement, and the tools that we can offer to the creators to stay on our platform.")],
     ["C008", "C009", "C010", "C011", "C012"], ["G003", "G004", "G005", "G006"], "represented", "优先级句拆入四个优先目标的 context，不另建目标。"),
    ("S2", ["C002", "C003", "C004"], "角色概述与关注领域，被 G003-G006 与 G001 更具体地承接；作为背景排除。", "DOC015:T009",
     "my role involves, you know, strategizing and implementing features that enhance the podcast experience for the end users as well as the creators"),
    ("S3", ["C001"], "'像终端用户一样'是工作原则，不是可验收结果；体验目的由具体目标承接。", "DOC015:T005",
     "you kind of also have to act like an end user to give them the right experience. The best experience."),
    ("S4", [("DOC015:T019", "also allowing users to input their interest openly by frequently giving them feedback forms to fill to tailor their experience.")],
     ["C013", "C014", "C015", "C016"], ["G007", "G008", "G011", "G038"], "represented", "推荐/反馈/多语言/扩触达四项分别建目标。"),
    ("S5", [("DOC015:T021", "The major metrics like we focus on our user engagement, our growth in active users and our retention.")],
     ["C017"], ["G038"], "represented", "指标并入 G038 的 context。"),
    ("S6", [("DOC015:T023", "for each and every, podcast we provide transcriptions and closed captions.")],
     ["C018", "C019", "C020", "C021"], ["G012", "G013", "G017", "G018"], "represented", "字幕、审核、质量标准、创作者建议分别承接。"),
    ("S7", [("DOC015:T025", "So we have a very strict sort of process pipeline that we follow.")],
     ["C022", "C023", "C024", "C025"], ["G013", "G014", "G015", "G016"], "represented", "质量流程四步分别拆分，均保留原文顺序与目的。"),
    ("S8", [("DOC015:T027", "we also implement targeted targeted advertising. So we show the users relevant ad according to what suits them minimizing disruption.")],
     ["C026", "C027", "C028"], ["G019", "G020", "G021"], "represented", "订阅、定向、广告负载三项独立。"),
    ("S9", [("DOC015:T029", "for new users, what we do is we try and minimize ads. So this encourages exploration.")],
     ["C029", "C030", "C031", "C032"], ["G023", "G024", "G025", "G007"], "represented", "新用户与长期用户策略分别承接；长期用户推荐并入 G007。"),
    ("S10", [("DOC015:T031", "we try and leverage our social sharing. So we try and integrate a social media of to basically enhance recommendations based on the contents that people are sharing with their friends or family.")],
     ["C033", "C034", "C035"], ["G007", "G008", "G010"], "represented", "引擎、偏好设置、社交分享分别承接。"),
    ("S11", [("DOC015:T033", "we try and diversify this way by offering them fresh and new content every time they log on.")],
     ["C036", "C037"], ["G008", "G009"], "represented", "定期提问并入 G008，多样化独立为 G009。"),
    ("S12", [("DOC015:T037", "this also really helps try and bring communities together, communities of users.")],
     ["C038", "C039", "C040", "C041"], ["G026", "G027", "G028", "G029"], "represented", "四项社区功能独立成目标；只对明确说明目的的歌单建'实现方式'联系。"),
    ("S13", [("DOC015:T039", "we bought over 2,000 new creators on our platform, offering them great deals which other platforms would not offer them")],
     ["C042", "C043", "C044"], ["G030", "G009"], "represented", "创作者引入独立；独特性与开放式内容并入 G009。"),
    ("S14", [("DOC015:T041", "this clear labeling helps us maintain the trust between users and the platform.")],
     ["C045", "C046", "C047"], ["G021", "G020", "G022"], "represented", "广告位置并入 G021，定向并入 G020，标注独立为 G022。"),
    ("S15", [("DOC015:T043", "not enabling the accessibility stuff which I mentioned earlier, so supporting multiple languages")],
     ["C048", "C049", "C050", "C051"], ["G011", "G031", "G032", "G033"], "represented", "多语言、语音/键盘、跨设备、延迟分别承接。"),
    ("S16", [("DOC015:T045", "our objective is to optimize our algorithms, such that you know, basically, we don't want to sacrifice our functionality and get more efficient day by day.")],
     ["C052", "C053", "C055"], ["G034", "G033", "G039"], "represented", "代码库分离、算法优化、团队投入分别承接。"),
    ("S17", ["C054"], "既有发布节奏与 sleep timer 示例，未形成新的可验收目标；示例不固化。", "DOC015:T045",
     "we also offer a very regular rollouts, if you've noticed. So over the course of 2 months, we, you know, have some or the other update where we implement a new feature."),
    ("S18", [("DOC015:T047", "we are trying to minimize our click so for example, to reach to a podcast earlier, a person had to click a search button.")],
     ["C056", "C057", "C058", "C059"], ["G035", "G036", "G009", "G031"], "represented", "点击、分享、每日 mix、无障碍分别承接。"),
    ("S19", [("DOC015:T049", "we have to be a whole lot subtler with it, I think. Kind of give them more avenues like I said previously to explore, but that the ones that do not deviate too much.")],
     ["C060"], ["G037"], "represented", "播客推荐的克制探索独立成目标。"),
    ("S20", [("DOC015:T053", "while our main focus is on the recommendation systems at the moment.")],
     ["C061", "C062"], ["G003"], "represented", "主要焦点与不牺牲 UI/UX 的约束并入 G003。"),
]

source_checks = []
for item in checks:
    if len(item) == 6:
        cid, quotes, cands, goals_, outcome, reason = item
        q = quotes if isinstance(quotes, list) else [quotes]
        source_checks.append({"check_id": cid,
                              "evidence_candidates": [ev(s, t) for s, t in q],
                              "candidate_ids": cands, "final_goal_ids": goals_,
                              "outcome": outcome, "reason": reason})
    else:
        cid, cands, reason, sid, quote = item
        source_checks.append({"check_id": cid,
                              "evidence_candidates": [ev(sid, quote)],
                              "candidate_ids": cands, "final_goal_ids": [],
                              "outcome": "excluded", "reason": reason})

WINDOWS = []
for n in range(1, 30):
    WINDOWS.append({"window_id": f"DOC015:W{n:04}", "status": "processed", "reason": ""})

ledger = {
    "model": "deepseek-v4.1-flash",
    "temperature": "unknown",
    "budget": "1 initial pass + <=2 repair rounds",
    "usage": "unknown",
    "skill_revision": "a5952d426b1624a3fcb2ce2829e1ae1ceb15e19dc3309d9571f3bc6b465deb6f",
    "prompt_revision": "task-prompt-v1",
    "planned_passes": 1,
    "stop_reason": "已完成全部 29 个窗口的逐窗捕获与全篇校正；关系与精化判断已完成，无新增证据需要继续补查。",
    "passes": [{"pass_id": "P1", "kind": "initial", "context": "isolated", "status": "completed",
                "window_results": WINDOWS}],
    "full_context_review": {
        "status": "completed",
        "reason": "逐窗读完 60 轮后回看全部问答：核对 T005 的'像终端用户'工作原则、T009 的角色概述（未另建根目标）、T011 的职责拆分、T017 的优先级与四项主目标、T019/T031/T033/T039 的推荐与多样化手段、T023/T025 的质量流程、T027/T041 的广告与透明性、T029 的新老用户差异、T037 的社区功能、T043/T045 的技术限制、T047 的 UI/UX、T049 的播客与音乐差异、T053 的未来优先级；同时核对指代（them/it 指播客、创作者或用户）、问题范围（T018 扩听众、T024 质量流程、T030 推荐动作、T038 饱和）、条件继承（新用户 vs 长期用户）与相反证据（广告须平衡、推荐不可过度偏离）。"},
    "entries": entries,
    "source_checks": source_checks,
}

# ---------------- decisions ----------------
R = []


def rel(rid, s, t, typ, status, quote, sid, rationale, conditions=None, assumptions=None):
    R.append({"relation_id": rid, "source_id": s, "target_id": t, "type": typ, "status": status,
              "conditions": conditions or [], "assumptions": assumptions or [],
              "rationale": rationale, "evidence_ids": [],
              "evidence_quotes": [ev(sid, quote)]})


rel("R1", "G007", "G003", "operationalization", "supported",
    "developing AI driven recommendation engines. So utilizing kind of the semantic memory and you know what sort of podcast users most like to listen to to match them with similar preferences.",
    "DOC015:T031",
    "访谈把 AI 引擎列为推荐行动，用语义记忆与偏好匹配用户；这是实现'登录即获得正确体验'的手段，方向为手段→目的。")
rel("R2", "G008", "G003", "operationalization", "supported",
    "also allowing users to input their interest openly by frequently giving them feedback forms to fill to tailor their experience.",
    "DOC015:T019",
    "让用户开放表达兴趣并据此 tailor experience，是推荐目标选定的实现方式。")
rel("R3", "G009", "G003", "contribution", "supported",
    "we try and diversify this way by offering them fresh and new content every time they log on.",
    "DOC015:T033",
    "新鲜多样化内容有助于登录时的推荐体验并避免算法投喂的单调，但不等于整体体验的实现，故为贡献而非精化。")
rel("R4", "G010", "G003", "operationalization", "supported",
    "we try and integrate a social media of to basically enhance recommendations based on the contents that people are sharing with their friends or family.",
    "DOC015:T031",
    "社交分享被明说用于 enhance recommendations，属于推荐目标的实现方式。")
rel("R5", "G011", "G004", "operationalization", "supported",
    "not enabling the accessibility stuff which I mentioned earlier, so supporting multiple languages",
    "DOC015:T043",
    "T043 把多语言支持明确列为 accessibility 措施，方向为具体手段→无障碍目标。")
rel("R6", "G011", "G038", "contribution", "supported",
    "we just want to broaden our reach.",
    "DOC015:T019",
    "多语言支持面向非英语人群，帮助扩大触达与听众基础；原文未声称足以保证增长。")
rel("R7", "G031", "G004", "operationalization", "supported",
    "allowing the users to navigate, spotify via voice or via their keyboards.",
    "DOC015:T043",
    "语音/键盘导航被明确归入无障碍措施，是 G004 的实现方式。")
rel("R8", "G012", "G004", "operationalization", "supported",
    "helps people with special needs also to get a hold of our content",
    "DOC015:T023",
    "逐播客字幕/转写以 special needs 用户获取内容为目的，属于无障碍目标的实现方式。")
rel("R9", "G026", "G005", "operationalization", "supported",
    "this also really helps try and bring communities together, communities of users.",
    "DOC015:T037",
    "歌单被明说有助于把用户社区聚在一起，是社区参与目标的实现方式。")
rel("R10", "G027", "G005", "operationalization", "proposed",
    "we also try and create a theme based groups and forums.",
    "DOC015:T037",
    "主题群组/论坛出现在'如何鼓励参与'的回答中，但原文未直接说明其与社区参与的因果；先列为待确认的实现方式。")
rel("R11", "G028", "G005", "operationalization", "proposed",
    "we also started recently hosting live events. So offering live podcast sessions and QA, with creators.",
    "DOC015:T037",
    "直播与问答是参与类功能，但原文未给出其促进社区参与的直接表述，保留待确认。")
rel("R12", "G029", "G005", "contribution", "proposed",
    "this kind of tells users who are currently looking at that podcast about how others feel about it",
    "DOC015:T037",
    "分享/评分按钮提供社会证明，可能促进参与；原文只说明'让用户看到他人感受'，未直接连到社区参与。")
rel("R13", "G013", "G017", "contribution", "supported",
    "we have algorithms in our back end to scan for such prohibited content",
    "DOC015:T025",
    "自动筛查违禁内容是质量门槛的一部分，直接帮助父目标；单独一项不足以覆盖音质/制作维度，故为贡献。")
rel("R14", "G014", "G017", "contribution", "supported",
    "Basically ensuring the audio quality and the production standards are up to mark",
    "DOC015:T025",
    "音质/制作标准评估是质量门槛的另一部分，直接帮助父目标。")
rel("R15", "G015", "G003", "operationalization", "supported",
    "which in turn helps the you know, giving the users what they actually need. In terms of suggestions.",
    "DOC015:T025",
    "按内容分类被明说有助于在 suggestions 中给用户真正需要的内容，属于推荐目标的实现方式。")
rel("R16", "G016", "G017", "contribution", "supported",
    "And we also take user feedback reviews.",
    "DOC015:T025",
    "用户评分/评论被纳入质量流程，帮助质量标准的评估，但不单独构成全部标准。")
rel("R17", "G018", "G006", "contribution", "proposed",
    "that in turn helps improve their podcasts",
    "DOC015:T023",
    "创作者优化建议是面向创作者的工具并帮助其改进节目；它是否促成'留在平台'原文未说，故为待确认贡献。")
rel("R18", "G025", "G019", "contribution", "proposed",
    "we also offer sometimes exclusive contents for our premium users.",
    "DOC015:T029",
    "专属内容是付费订阅的附加价值，可能帮助订阅目标；原文未说明其对订阅转化的作用，保留待确认。")
rel("R19", "G033", "G003", "contribution", "supported",
    "We really don't wanna process such huge amounts of data that it kind of ruins the user experience because of the low, latent high latency",
    "DOC015:T043",
    "控制数据处理与延迟是为了不让推荐实现破坏体验，直接帮助推荐目标。")
rel("R20", "G023", "G003", "contribution", "proposed",
    "for new users, what we do is we try and minimize ads. So this encourages exploration.",
    "DOC015:T029",
    "新用户少广告鼓励探索，可能改善首次推荐体验；原文目的是探索而非推荐体验本身，保留待确认。")
rel("R21", "G036", "G005", "contribution", "proposed",
    "users can directly just send Instagram or Whatsapp messages onto their respective groups about whatever they like.",
    "DOC015:T047",
    "把节目分享到群组可能促进社区互动，但原文只描述分享功能，未说明参与结果。")
rel("R22", "G037", "G003", "contribution", "proposed",
    "we have to be a whole lot subtler with it, I think.",
    "DOC015:T049",
    "播客推荐需克制、避免大幅偏离，是在保护推荐体验；原文未直接说其提升体验，保留待确认。")
rel("R23", "G002", "G003", "contribution", "supported",
    "And which in turn helps and personalize recommendations and stuff.",
    "DOC015:T011",
    "后端系统的效率被明说有助于个性化推荐，直接帮助推荐目标。")

groups = [
    {"group_id": "GR1", "parent_id": "G017", "child_ids": ["G013", "G014"], "kind": "and",
     "status": "supported", "completeness": "complete",
     "rationale": "T025 描述每个播客先经自动筛查违禁内容，再评估音质与制作标准；在本任务假设下，这两项共同构成平台的质量门槛，缺一项则'满足高质量标准'不成立。",
     "assumptions": ["原文把播客质量标准界定为违禁内容筛查与音质/制作标准两项；字幕、创作者优化建议等其他措施不计入该父目标的必要子项。"],
     "evidence_ids": [],
     "evidence_quotes": [ev("DOC015:T025", "So we have a very strict sort of process pipeline that we follow.")],
     "relation_ids": ["R13", "R14"],
     "checks": [
         {"kind": "normal", "origin": "analysis_assumption",
          "scenario": "一集新播客上传后，后端算法未检出违禁内容，且音质与制作标准达到要求 → 该播客满足平台质量标准并进入分发。",
          "outcome": "supports", "rationale": "两项检查同时通过时，按原文界定的质量标准即被满足。"},
         {"kind": "exception", "origin": "analysis_assumption",
          "scenario": "一集播客只有一项达标（制作精良但含违禁内容，或内容干净但音质/制作不达标）→ 两项检查同时存在才能拦截。",
          "outcome": "supports", "rationale": "部分失败情境说明两个子目标缺一不可，AND 结构覆盖该异常情形。"}]},
    {"group_id": "GR2", "parent_id": "G004", "child_ids": ["G011", "G031", "G012"], "kind": "and",
     "status": "proposed", "completeness": "partial",
     "rationale": "T043 把多语言、语音/键盘导航列为无障碍措施，T023 的字幕面向特殊需求用户；三者覆盖原文点名的无障碍手段，但原文未证明它们对所有障碍类型充分，故保留为待确认组。",
     "assumptions": ["原文列举的无障碍措施为多语言、语音/键盘导航与字幕三项；未把其他无障碍能力纳入父目标范围。"],
     "evidence_ids": [],
     "evidence_quotes": [ev("DOC015:T017", "improving accessibility features in our platform is of utmost importance to us.")],
     "relation_ids": ["R5", "R7", "R8"],
     "checks": [
         {"kind": "normal", "origin": "analysis_assumption",
          "scenario": "视障用户用语音/键盘导航找到节目，听障用户读字幕，非英语用户以母语浏览 → 三类需求被三项子目标覆盖。",
          "outcome": "supports", "rationale": "三项措施分别对应原文点名的使用障碍与语言障碍。"},
         {"kind": "exception", "origin": "analysis_assumption",
          "scenario": "聋盲用户既无法读字幕也难以用语音导航，需要盲文或触觉通道 → 现有三项未覆盖。",
          "outcome": "unknown", "rationale": "原文没有涉及该类障碍，无法判断父目标是否应包含其他无障碍能力，故充分性存疑。"}]},
]

questions = [
    {"target_type": "group", "target_id": "GR2",
     "message": "该组仅覆盖原文点名的多语言、语音/键盘与字幕；聋盲或认知障碍用户的需求未出现。父目标是否应限定为这三项措施，还是需要补充其他无障碍能力？"},
    {"target_type": "group", "target_id": "GR1",
     "message": "T023 还把字幕与创作者优化建议称为确保高质量标准的手段，而 GR1 只用违禁内容筛查与音质/制作两项构成父目标。质量标准的范围是否应扩大到这些措施？"},
    {"target_type": "model", "target_id": "DOC015-goal-model",
     "message": "推荐（G003）与社区参与（G005）各有多个手段目标，但原文没有足以声称'共同满足即实现父目标'的依据，故未建成立组；是否需要补充验收标准或进一步拆分？"},
    {"target_type": "model", "target_id": "DOC015-goal-model",
     "message": "以下配对已检查但未建立联系（原文无可引用依据）：G032 跨设备一致 ↔ G034 代码库分离（分属体验一致与内存约束两个目的）；G030 创作者引入 ↔ G009 避免饱和（T039 为并列措施，末句概括未绑定单项）；G039 团队投入 ↔ G020/G003（仅组织背景）；G022 广告标注 ↔ G019 订阅（无因果句）；G035 减少点击 ↔ G038 听众增长（T047 末句泛指多种小体验，无法绑定单项）；G036 分享渠道 ↔ G003 推荐（分享 UX 不是推荐信号）；G006 创作者工具 ↔ G030 引入创作者（对象不同）。另 specialization 与 precedes 两类在全文均未找到可引用原句，故未建这两类边。"},
]

review_questions = [
    {"candidate_ids": ["G009", "G037"],
     "question": "G009 要求提供超出用户明确请求的新内容，G037 又要求推荐不要偏离既有兴趣太远；原文没有给出两者的边界或优先级，应如何取舍？",
     "reason": "两条目标方向相反，直接影响推荐手段的选择与验收。"},
]

limitations = [
    "访谈转写存在识别噪声（如 'machine requirements'、'10 to 15Â min'、重复词），本任务按原文字面引用，未做拼写修正。",
    "全部目标来自单一受访者的自述，未独立核实 Spotify 的实际执行情况或指标数据。",
    "G039 的组织投入目标不直接影响播客产品结果，未找到与平台目标之间有原文依据的联系，保留为独立目标。",
]

spec = {
    "document_id": "DOC015",
    "status": "completed",
    "raw_candidates": C,
    "goals": G,
    "review_questions": review_questions,
    "limitations": limitations,
    "ledger": ledger,
    "decisions": {"relations": R, "groups": groups, "questions": questions, "reassessments": []},
}

(A / "spec.json").write_text(json.dumps(spec, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("candidates", len(C), "goals", len(G), "relations", len(R), "groups", len(groups))
print("goals without provenance:", [g["candidate_id"] for g in G
                                    if g["candidate_id"] not in {x for e in entries for x in e["final_goal_ids"]}])
