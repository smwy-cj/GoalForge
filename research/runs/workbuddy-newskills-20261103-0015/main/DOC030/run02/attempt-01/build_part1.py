# -*- coding: utf-8 -*-
"""生成 spec.json：所有 quote 均先对 source/DOC030.json 的 turn 文本做精确子串校验。"""
import json
from pathlib import Path

BASE = Path(__file__).resolve().parent
data = json.loads((BASE / "source" / "DOC030.json").read_text(encoding="utf-8"))
TURNS = {t["source_id"]: t["text"] for t in data["turns"]}

errors = []


def ev(sid, quote, role="basis"):
    txt = TURNS[sid]
    if quote not in txt:
        errors.append((sid, quote))
        return {"source_id": sid, "quote": quote, "role": role}
    if txt.count(quote) > 1:
        errors.append((sid, "AMBIGUOUS: " + quote))
    return {"source_id": sid, "quote": quote, "role": role}


def win_id(start_turn_index):
    # 窗口 4 轮 / 步长 2，起点为偶数轮
    return "DOC030:W%04d" % (start_turn_index // 2 + 1)


RAW = []


def cand(cid, statement, modality, ctx, origin, pass_id, evs):
    RAW.append({
        "candidate_id": cid, "statement": statement, "actor": "Stakeholder",
        "modality": modality, "context": ctx, "origin": origin,
        "pass_id": pass_id, "evidence": evs,
    })


cand("C001",
     "Started practicing coding questions in grade 11 because a good computer contest score helps university applications.",
     "past purposeful action (explicit)",
     ["grade 11", "for university applications"], "explicit", "P1",
     [ev("DOC030:T001", "because, I'm doing a computer contest for university applications")])

cand("C002",
     "Uses several platforms to practice coding questions, mainly for job interviews.",
     "reported habit (explicit)",
     ["several platforms", "during the first internship search in the 3rd year"], "explicit", "P1",
     [ev("DOC030:T001", "I use several platforms to practice coding questions, and I practice them mainly for the job interviews")])

cand("C003",
     "Uses LeetCode as the primary platform because companies take interview questions, or variations of them, from LeetCode.",
     "explicit stated reason for platform choice",
     ["industry use of LeetCode questions"], "explicit", "P1",
     [ev("DOC030:T003", "all the companies take questions or variations of the questions from the leetcode, and it's the primary reason I use leetcode")])

cand("C004",
     "Discusses the same question with a friend, referring to it so that both can work on it together.",
     "stated benefit (explicit)",
     ["friend practices on the same platform"], "explicit", "P1",
     [ev("DOC030:T003", "one other benefits that we can discuss like the same question with my friend"),
      ev("DOC030:T003", "It's really easy for us to refer to the question. And we can do this to together")])

cand("C005",
     "Uses GeeksForGeeks to find better explained solutions that walk through the exact algorithm, because LeetCode solutions and descriptions are not helpful or intuitive.",
     "explicit stated purpose",
     ["LeetCode solution write-ups not helpful"], "explicit", "P1",
     [ev("DOC030:T003", "I mainly use it to find find a like more explained solution because on the leetcode platform, like the solutions are told, and the descriptions are not really helpful"),
      ev("DOC030:T003", "It actually, like, walk through the the exact algorithm")])

cand("C006",
     "Gets LeetCode question numbers from a friend who was just interviewed, so he can practice those exact questions and be more prepared for his interviews.",
     "explicit stated purpose",
     ["friend has just done a job interview", "same platform"], "explicit", "P1",
     [ev("DOC030:T005", "So he just sent me, like the the leetcode question numbers to me, so I can directly practice the the question numbers and and get used to it, so I can be more prepared for my interviews")])

cand("C007",
     "Avoids the alternative where a friend on a different platform would have to describe the question and search all questions online to find it for him.",
     "explicit counterfactual / cost of alternative",
     ["friend not using the same platform"], "explicit", "P1",
     [ev("DOC030:T005", "if we are not using the same platform in leetcode that my friend would need to describe, like the question to me, and and to look for like, through all the questions online, trying to find the question for me to practice")])

cand("C008",
     "Practices NeetCode's concise list of questions that are more popular in job interviews, rather than random LeetCode questions.",
     "explicit stated choice",
     ["questions curated and categorized by NeetCode"], "explicit", "P1",
     [ev("DOC030:T007", "So I chose neetcode because it gives me like a more a more concise list of the questions that I should be practicing"),
      ev("DOC030:T007", "because these questions are more popular in in the job interviews. So I use needcode for this purpose")])

cand("C009",
     "Uses LeetCode to try random questions, discover a variety of questions and find algorithms he has not learned yet, as a way to test himself.",
     "explicit stated use",
     ["separate purpose from NeetCode practice"], "explicit", "P1",
     [ev("DOC030:T007", "I just want to try a random question to just test myself or I want to discover, like a new question, or to to see if there's a new algorithm that I haven't learned"),
      ev("DOC030:T007", "So I use leetcode to like, discover a variety of different questions, and I used NeetCode to practice the questions specific for job interviews")])

cand("C010",
     "The main purpose of practicing coding questions is to get a job.",
     "explicit statement of main purpose",
     [], "explicit", "P1",
     [ev("DOC030:T009", "Oh, so the main purpose is just to get a job")])

cand("C011",
     "Wants to practice coding skills so they are beneficial in his daily work as a student and in his work if he gets a position at a company.",
     "explicit wish",
     [], "explicit", "P1",
     [ev("DOC030:T009", "But furthermore, I want to like practice my coding skills. So it would be beneficial in my daily work as a student, but also my work if I acquire a position at a company")])

cand("C012",
     "Sets milestones per question category: finish all the questions in one category (e.g. the ~10 array questions NeetCode lists) and then the milestone is fulfilled.",
     "explicit routine description",
     ["NeetCode summarizes each category into about 10 questions"], "explicit", "P1",
     [ev("DOC030:T011", "I basically just set a milestone that I want to finish all the array questions in this category in the neetcode"),
      ev("DOC030:T011", "if I finish practicing like a question, like all the questions in this category, I I will fulfill my masterm")])

cand("C013",
     "During the interviewing season, does about 10 questions a day or more when his mood is okay, his brain is functioning and he has a lot of time.",
     "explicit habit with conditions",
     ["interviewing season", "mood okay", "brain functioning", "a lot of time"], "explicit", "P1",
     [ev("DOC030:T013", "usually if my mood is okay, I can do like 10 questions a day or more. If I if my brain is functioning and I have a lot of time to go through the questions")])

cand("C014",
     "Does about 2 easy-to-medium questions as a refresher, to keep his brain functioning and not get rusty over time.",
     "explicit habit with purpose",
     ["refresher mode"], "explicit", "P1",
     [ev("DOC030:T013", "I will just do like 2 questions, and they can just be like an easy to medium level question, just to keep my brain functioning, and just to not be so rusty. Over the time")])

cand("C015",
     "Practices daily when he knows an interview is coming up, because practicing right before the interview leaves the brain more functioning and prepares him better.",
     "explicit habit and stated reason",
     ["interview scheduled"], "explicit", "P1",
     [ev("DOC030:T015", "I practice daily if if I really want to practice, and I feel that and I will practice daily if I know that an interview is coming is coming up")])

cand("C016",
     "Allocates a big chunk of time in a day to sit down and go through problems patiently, without distraction.",
     "explicit necessity statement",
     ["patience required", "no distraction"], "explicit", "P1",
     [ev("DOC030:T015", "you need to like allocate a good chunk of the time for you to sit down and go through the practice go through the problems like more patiently"),
      ev("DOC030:T015", "You cannot have like distraction. So usually, I just allocate like a big chunk of time for a day")])

cand("C017",
     "For question types he is not familiar with, spends about an hour, concludes he cannot solve it on his own, and then goes to look at the solutions.",
     "explicit practice rule",
     ["unfamiliar algorithms such as monotonic stack"], "explicit", "P1",
     [ev("DOC030:T017", "then I cannot solve it. Basically like, no matter how much time I spend, like, I usually spend an hour. And then to conclude that no, I cannot do this on my own. So I will go look at the solutions")])

cand("C018",
     "Takes about an hour after reading the solution to really comprehend it and then tries the question himself.",
     "explicit practice rule",
     ["after consulting the solution"], "explicit", "P1",
     [ev("DOC030:T017", "and also take like an hour to really comprehend the solution, and try yourself")])

cand("C019",
     "Goes back to a question some other time after learning it from the solution, to make sure he does not forget it.",
     "explicit stated importance",
     ["after solution-assisted practice"], "explicit", "P1",
     [ev("DOC030:T017", "it's also really important to go back to this question some other time to make sure that you don't forget")])

cand("C020",
     "Targets about 20 to 40 minutes for medium and hard questions and about 10 minutes for easy questions.",
     "explicit target",
     ["difficulty labels assigned by the platform"], "explicit", "P1",
     [ev("DOC030:T019", "I usually practice medium hard questions and target like within, like 20 to 40"),
      ev("DOC030:T019", "see that it is an easy question I would just allocate like, for example, like 10")])

cand("C021",
     "Uses the platform difficulty labels only as a rough guide, because the solving time is not 100% fixed to the difficulty.",
     "explicit qualification",
     ["some medium questions take longer than hard ones because of edge cases"], "explicit", "P1",
     [ev("DOC030:T019", "the time is not really fixed. It's not 100% fixed to the difficulty"),
      ev("DOC030:T021", "But I usually use it for just get a rough idea of how long I should complete this question")])

cand("C022",
     "When he spends more time than the recommended time, practices more questions in that category so he can do better next time.",
     "explicit stated reaction",
     [], "explicit", "P1",
     [ev("DOC030:T019", "And if I spend more time than then, like this recommended time. Then I will. I will just try to practice more on this category of questions, so I can do better next time")])

cand("C023",
     "Practices the problem categories he is not familiar with, using the platform's category grouping.",
     "explicit stated preference",
     ["problems are categorized on LeetCode and NeetCode"], "explicit", "P1",
     [ev("DOC030:T023", "They categorize coding problems. So I can just practice the categories that I am not familiar with")])

cand("C024",
     "Chooses question difficulty according to his state: an easy question when he is in a bad mood, hard questions when he really has the brain for it.",
     "explicit stated habit",
     ["difficulty categorization"], "explicit", "P1",
     [ev("DOC030:T023", "if I'm in a bad mood, I can just go to an easy question to feel good about myself. and I can practice hard questions when I really have the brain for it")])

cand("C025",
     "Jumps to another similar question linked under a problem so he can keep practicing questions in the same category.",
     "explicit stated helpfulness",
     ["similar-question link on the problem page"], "explicit", "P1",
     [ev("DOC030:T023", "there's a button under the problem that lets you to jump to another similar question. So you can keep practicing the a. The question in this in the same category")])

cand("C026",
     "Selects a question in the chosen category that does not have a completion check mark, i.e. one he has not completed before.",
     "explicit workflow step",
     ["check mark means completed before"], "explicit", "P1",
     [ev("DOC030:T025", "I will select the one that doesn't have a check mark. So all the check mark means that I have completed those questions before, so I will try to find one that I haven't complete to to practice it")])

cand("C027",
     "After coding, submits the solution to see whether it passed, and can view how well the solution compares with other people's.",
     "explicit workflow description",
     ["three-panel problem page", "customizable test cases"], "explicit", "P1",
     [ev("DOC030:T025", "after you finish coding, you can just click the submit to see if it passed or not, and and you can also view your view how well, the solution is comparing to other other people")])

cand("C028",
     "Wants to be able to submit again right after a small correction; the platform's 'submitting too quickly' wait annoys him and slows him down.",
     "complaint implying a wanted state (explicit affect)",
     ["after clicking submit and noticing a missed else statement"], "explicit", "P1",
     [ev("DOC030:T027", "If I click submit right after that the platform doesn't allow me to do that, because it says like, you are submitting things too quickly"),
      ev("DOC030:T027", "And you need to wait for a while to submit again. So I think that's really annoying for me. So that's really slows me down")])

cand("C029",
     "Finds the post-submission performance figure unreliable: identical code submitted again shows degraded performance and it does not reflect how good the code is.",
     "complaint / belief about metric (explicit)",
     ["same code from two years ago showed degraded performance"], "explicit", "P1",
     [ev("DOC030:T027", "I find that the performance is not always correct. For example, I tried to submit the same code I coded like 2 years ago, and then the performance, like degraded for some reason. But the code is exactly the same"),
      ev("DOC030:T027", "it really does not reflect how well my code is. It just tells me that I am using the optimal algorithm")])

cand("C030",
     "Measures his skill by timing how long a solve takes against his targets of 20 to 30 minutes for medium and 20 to 40 minutes for hard problems, using the on-page timer.",
     "explicit method",
     ["timer on the problem page, start/stop"], "explicit", "P1",
     [ev("DOC030:T029", "I usually just time myself on how long it takes for me to solve like a problem again for meeting problem. I'm targeting 20 to 30"),
      ev("DOC030:T029", "So the timer thing is really helpful. If I want to measure my skills")])

cand("C031",
     "Wants the platform to add more test cases from the start, because the one to three given cases do not cover all the things he should care for.",
     "explicit feature wish",
     ["currently only one to three test cases", "must submit to discover a failing case"], "explicit", "P1",
     [ev("DOC030:T031", "I really want it to add more test cases, because usually this, they just give us like one to 3 test case, and sometimes the test case it it's not really cover, like all the things you should care for"),
      ev("DOC030:T031", "So I really want it to add more tests like from the start. So we can code towards so we can infer what is missing from those test cases")])

cand("C032",
     "Wants other users to be able to add their custom test cases to the existing test cases, to use as a reference for whether he is on the right track.",
     "explicit feature wish",
     ["user-contributed test cases"], "explicit", "P1",
     [ev("DOC030:T031", "allow other users to add their custom at their test cases to the existing test case, so we can use them as a reference on whether or not. We are on the right track when we are coding")])

cand("C033",
     "Wants the platform to propose and display an approximate recommended solving time per question, instead of relying only on his own targets.",
     "explicit feature wish",
     ["his own 20-30 min target is personal", "edge cases make some medium questions slower than hard ones"], "explicit", "P1",
     [ev("DOC030:T031", "I also wanted to provide, like approximately, how much time we would need to take to solve for solve a question"),
      ev("DOC030:T031", "So I really think it's helpful for them to propose like a recommended time for solving a question")])

cand("C034",
     "Sees his improvement over time through the platform's tracking of all questions done and how many, which gives him confidence.",
     "explicit stated value (current capability)",
     ["about 200 questions done so far"], "explicit", "P1",
     [ev("DOC030:T033", "So I can like literally see my improvements over time, and it also have a feature to to track all the questions I did, and how many questions I did"),
      ev("DOC030:T033", "I have, like 200 questions done like it really gives me confidence")])

cand("C035",
     "Wants to be more confident and less nervous when answering questions in job interviews.",
     "explicit outcome of practice",
     ["job interview"], "explicit", "P1",
     [ev("DOC030:T033", "So in my job interview I can be more confident and not be so nervous when I am answering questions")])

cand("C036",
     "Practices weekly-contest questions, which are worded differently, to gain the reading skill of transforming a new set of questions into something he practiced before.",
     "explicit stated benefit",
     ["contest questions worded differently from commonly practiced ones"], "explicit", "P1",
     [ev("DOC030:T035", "the questions from the weekly contest. They are they are worded differently than what's being commonly practiced by people"),
      ev("DOC030:T035", "It helps me to gain the reading skills, to transform, like a new set, a new set of questions and then transform it to something that I practiced before")])

cand("C037",
     "Uses whether he can do the weekly-contest questions as another metric to evaluate his coding skills.",
     "explicit stated use",
     [], "explicit", "P1",
     [ev("DOC030:T035", "It's just really a another metric that I use to evaluate my coding skills. Whether or not I can do the weekly contest questions")])

cand("C038",
     "Picks problems from the weekly contest without entering the contest, because the contest has a fixed Sunday time and the contest environment might be too stressful.",
     "explicit stated preference with reasons",
     ["fixed contest time on Sunday", "not always available on Sunday"], "explicit", "P1",
     [ev("DOC030:T037", "But for me, personally, I just pick the problem from the weekly contest, and I don't like enter the contest myself, because they have a specific time"),
      ev("DOC030:T037", "I feel that in the contest. Environment might be too stressful. So I just pick the questions from the contest. But I don't really join the contest")])

cand("C039",
     "Describes how a contest looks: participants write code on their own, a passing submit shows the username on the leaderboard, and others' finish times are visible.",
     "platform mechanism description",
     ["weekly contest"], "explicit", "P1",
     [ev("DOC030:T039", "once you click, submit your and your all of your test cases are passing like you can see your username on like the leaderboard or something"),
      ev("DOC030:T041", "you can view other people if they finish early like, and you can view their like, how much time they take to finish the contest")])

cand("C040",
     "Advises newcomers to start with easy and medium questions and not to panic if they cannot solve them.",
     "advice to others (explicit)",
     ["tips for someone new to these platforms"], "explicit", "P1",
     [ev("DOC030:T043", "I would say. definitely start with the easy medium questions. And don't really panic if you can stop them")])

cand("C041",
     "Advises looking at the solution only after hours of being stuck and having no idea, not the first time seeing the question.",
     "advice to others (explicit)",
     ["tips for someone new to these platforms"], "explicit", "P1",
     [ev("DOC030:T043", "Don't look at a solution when you 1st time seeing the question, but after you panic for like hours, you should look at the solution")])

cand("C042",
     "Thanks the interviewer at the end of the interview.",
     "closing courtesy (explicit)",
     [], "explicit", "P1",
     [ev("DOC030:T045", "Thank you.")])

GOALS = []


def goal(gid, statement, ctx, origin, inference, evs, label, rationale):
    GOALS.append({
        "candidate_id": gid, "statement": statement, "actor": "Stakeholder",
        "context": ctx, "origin": origin, "inference": inference, "evidence": evs,
        "judgment": {"label": label, "rationale": rationale, "supported_parts": [],
                     "unsupported_parts": [], "assumptions": [], "reasoning_steps": []},
    })


goal("G001",
     "Use LeetCode as the main practice platform because companies take interview questions, or variations of them, from LeetCode.",
     ["LeetCode question pool overlaps with company interview questions"], "explicit", None,
     [ev("DOC030:T003", "all the companies take questions or variations of the questions from the leetcode, and it's the primary reason I use leetcode")],
     "direct", "原句明确说自己主要用 LeetCode，并给出理由：公司面试题或变体取自 LeetCode。主体、对象、方式与强度一致。")

goal("G002",
     "Share a problem by its LeetCode question number with friends so that both can open the exact same question and work on or discuss it together.",
     ["both use the same platform"], "explicit", None,
     [ev("DOC030:T003", "one other benefits that we can discuss like the same question with my friend"),
      ev("DOC030:T003", "It's really easy for us to refer to the question. And we can do this to together")],
     "direct", "T003 明确说与朋友讨论同一题、用题号指代很方便、可以一起做；T005 补充同平台发题号可直接打开原题。")

goal("G003",
     "Use GeeksForGeeks for more fully explained solutions that walk through the exact algorithm, when LeetCode's solution write-ups and descriptions are not helpful or intuitive.",
     ["LeetCode solutions are terse and the descriptions are not helpful"], "explicit", None,
     [ev("DOC030:T003", "I mainly use it to find find a like more explained solution because on the leetcode platform, like the solutions are told, and the descriptions are not really helpful"),
      ev("DOC030:T003", "It actually, like, walk through the the exact algorithm")],
     "direct", "原句直接说明用 GeeksForGeeks 的目的是找讲得更细、逐步走算法的题解，并给出触发条件（LeetCode 题解与描述不直观）。")

goal("G004",
     "Practice the exact problems a friend was recently asked in an interview, using the question numbers he sends, so as to be better prepared for his own interviews.",
     ["same platform so a question number identifies the problem"], "explicit", None,
     [ev("DOC030:T005", "So he just sent me, like the the leetcode question numbers to me, so I can directly practice the the question numbers and and get used to it, so I can be more prepared for my interviews")],
     "direct", "原句明确：朋友面试后发来 LeetCode 题号，他直接练这些题、熟悉它们，从而更好地准备自己的面试。")

goal("G005",
     "Practice a concise, curated list of the questions that are most popular in job interviews on NeetCode, rather than random LeetCode questions.",
     ["NeetCode's list is concise and categorized"], "explicit", None,
     [ev("DOC030:T007", "So I chose neetcode because it gives me like a more a more concise list of the questions that I should be practicing"),
      ev("DOC030:T007", "because these questions are more popular in in the job interviews. So I use needcode for this purpose")],
     "direct", "原句明确选择 NeetCode 练“应该练的”精简清单，理由是该清单题目在面试中更常出现，并对比随机 LeetCode 题。")

goal("G006",
     "Use LeetCode to try random questions and discover new questions and algorithms he has not learned yet, as a way to test himself.",
     ["purpose kept separate from interview-specific practice"], "explicit", None,
     [ev("DOC030:T007", "I just want to try a random question to just test myself or I want to discover, like a new question, or to to see if there's a new algorithm that I haven't learned"),
      ev("DOC030:T007", "So I use leetcode to like, discover a variety of different questions, and I used NeetCode to practice the questions specific for job interviews")],
     "direct", "原句明确把 LeetCode 用于随机自测、发现新题与新算法，与 NeetCode 的面试清单用途区分。")

goal("G007",
     "Get a job, which he names as the main purpose of practicing coding questions.",
     [], "explicit", None,
     [ev("DOC030:T009", "Oh, so the main purpose is just to get a job")],
     "direct", "受访者自称练题的主要目的就是拿到工作；T001 也说自己主要为了面试练题。属显式总体目的，未替其扩展为其他目标。")

goal("G008",
     "Practice his coding skills so that they are useful in his daily work as a student and in his work once he has a position at a company.",
     [], "explicit", None,
     [ev("DOC030:T009", "But furthermore, I want to like practice my coding skills. So it would be beneficial in my daily work as a student, but also my work if I acquire a position at a company")],
     "direct", "原句明确希望在拿工作之外也练好编程能力，使其在学业日常与入职后的工作中受益。")

goal("G009",
     "Set category-based milestones and finish all the questions in one category (for example the roughly 10 array questions NeetCode lists) before moving on.",
     ["NeetCode summarizes each category into about 10 questions"], "explicit", None,
     [ev("DOC030:T011", "I basically just set a milestone that I want to finish all the array questions in this category in the neetcode"),
      ev("DOC030:T011", "if I finish practicing like a question, like all the questions in this category, I I will fulfill my masterm")],
     "direct", "原句明确以“练完某分类全部题目”为里程碑，并说明完成即达成该里程碑。")

goal("G010",
     "Practice about 10 or more questions a day during interview season, when his mood is okay, his brain is functioning and he has a lot of time.",
     ["during the interviewing season", "only when mood and time allow"], "explicit", None,
     [ev("DOC030:T013", "usually if my mood is okay, I can do like 10 questions a day or more. If I if my brain is functioning and I have a lot of time to go through the questions"),
      ev("DOC030:T013", "I usually just practicing code practice code questions during the interviewing season")],
     "direct", "原句给出数量（10 题以上/天）、时段（面试季）与三项条件（心情、脑力、时间），全部保留为条件而非无条件承诺。")

goal("G011",
     "Do about 2 easy-to-medium questions as a refresher, to keep his brain functioning and to avoid getting rusty over time.",
     ["when he only wants a refresher"], "explicit", None,
     [ev("DOC030:T013", "I will just do like 2 questions, and they can just be like an easy to medium level question, just to keep my brain functioning, and just to not be so rusty. Over the time")],
     "direct", "原句明确 refresher 情境下做约 2 道 easy/medium 题，并给出目的（保持脑力、避免生疏），属避免型结果。")

goal("G012",
     "Practice daily when he knows an interview is coming up, since practicing right before the interview leaves his brain more functioning and prepares him better.",
     ["a scheduled interview"], "explicit", None,
     [ev("DOC030:T015", "I practice daily if if I really want to practice, and I feel that and I will practice daily if I know that an interview is coming is coming up"),
      ev("DOC030:T015", "Because after you practice right before the interview, your your brain is more functioning and you can prepare better")],
     "direct", "原句把每日练习绑定到“知道面试临近”这一触发条件，并给出效果理由；条件随目标保留。")

goal("G013",
     "Allocate a large block of time in the day to sit down and work through the problems patiently, without distraction.",
     ["practice requires patience", "no distraction"], "explicit", None,
     [ev("DOC030:T015", "you need to like allocate a good chunk of the time for you to sit down and go through the practice go through the problems like more patiently"),
      ev("DOC030:T015", "You cannot have like distraction. So usually, I just allocate like a big chunk of time for a day")],
     "direct", "原句用“need to”表述必要条件：必须留出大块时间、耐心、无干扰地练；强度保留为必要条件。")

goal("G014",
     "After about an hour of failing to solve a question of an unfamiliar type on his own, stop and go look at the solutions.",
     ["question types he is not familiar with (e.g. monotonic stack)", "after about an hour of trying"], "explicit", None,
     [ev("DOC030:T017", "then I cannot solve it. Basically like, no matter how much time I spend, like, I usually spend an hour. And then to conclude that no, I cannot do this on my own. So I will go look at the solutions")],
     "direct", "原句给出触发条件（不熟题型、自己练约一小时仍解不出）与动作（去看题解），条件与顺序都保留。")

goal("G015",
     "Spend about an hour working through the solution to really comprehend it and then try the question himself.",
     ["after consulting the solution"], "explicit", None,
     [ev("DOC030:T017", "and also take like an hour to really comprehend the solution, and try yourself")],
     "direct", "原句明确约一小时理解题解并自己再试；两个环节属同一学习动作的前后步骤，未再拆成独立目标。")

goal("G016",
     "Go back to a question he solved with the help of the solution at some later time, so that he does not forget it.",
     ["after solution-assisted practice"], "explicit", None,
     [ev("DOC030:T017", "it's also really important to go back to this question some other time to make sure that you don't forget")],
     "direct", "原句明确强调日后回看已用题解学会的题，以防遗忘；目的（避免遗忘）保留。")

goal("G017",
     "Solve questions within difficulty-based target times: about 10 minutes for an easy question and 20 to 40 minutes for medium and hard questions, treating the platform's labels as only a rough guide.",
     ["difficulty labels are assigned by the platform, not by him",
      "time is not 100% fixed to difficulty: some medium questions take longer than hard ones because of edge cases"], "explicit", None,
     [ev("DOC030:T019", "I usually practice medium hard questions and target like within, like 20 to 40"),
      ev("DOC030:T019", "see that it is an easy question I would just allocate like, for example, like 10"),
      ev("DOC030:T021", "But I usually use it for just get a rough idea of how long I should complete this question")],
     "direct", "原句给出按难度的时间目标（easy 约 10 分钟、medium/hard 20-40 分钟），同时限定标签只是粗略参考、时间并非与难度完全绑定；两处保留在同一目标的条件中，不另立目标。")

goal("G018",
     "When a solve takes longer than the recommended time, practice more questions in that category so as to do better next time.",
     ["trigger: exceeding the recommended time for the question"], "explicit", None,
     [ev("DOC030:T019", "And if I spend more time than then, like this recommended time. Then I will. I will just try to practice more on this category of questions, so I can do better next time")],
     "direct", "原句明确超时后的补救动作（多练该分类）与目的（下次更好），触发条件保留。")

goal("G019",
     "Practice the question categories that he is not familiar with.",
     ["problems are grouped by category on the platforms"], "explicit", None,
     [ev("DOC030:T023", "They categorize coding problems. So I can just practice the categories that I am not familiar with")],
     "direct", "原句直接说分类功能让他可以专练不熟悉的分类。")

goal("G020",
     "Match the question difficulty to his current state: easy questions when he is in a bad mood, and hard questions when he really has the brain for them.",
     ["difficulty categories provided by the platform"], "explicit", None,
     [ev("DOC030:T023", "if I'm in a bad mood, I can just go to an easy question to feel good about myself. and I can practice hard questions when I really have the brain for it")],
     "direct", "原句明确两种情境下的难度选择依据（心情差→easy，脑力足→hard）；属有条件的选择偏好，未升级为强制。")

goal("G021",
     "Use the similar-question link under a problem to jump to another question in the same category and keep practicing there.",
     ["similar-question button on the problem page"], "explicit", None,
     [ev("DOC030:T023", "there's a button under the problem that lets you to jump to another similar question. So you can keep practicing the a. The question in this in the same category")],
     "direct", "原句说明用相似题跳转以在同一分类里继续练，受访者称其很有帮助。")

goal("G022",
     "Pick a problem in the chosen category that he has not completed before, rather than one already marked with a completion check.",
     ["check mark means the question was completed before"], "explicit", None,
     [ev("DOC030:T025", "I will select the one that doesn't have a check mark. So all the check mark means that I have completed those questions before, so I will try to find one that I haven't complete to to practice it")],
     "direct", "原句明确选未做过（无勾选）的题来练；属流程中的真实选择意图，非机械操作步骤。")

goal("G023",
     "Submit his solution and check whether it passes the test cases.",
     ["test cases provided on the problem page"], "explicit", None,
     [ev("DOC030:T025", "after you finish coding, you can just click the submit to see if it passed or not")],
     "direct", "原句明确提交后查看是否通过测试用例；“比较他人表现”的部分另属平台描述，未并入本目标。")

goal("G024",
     "Be able to submit again immediately after a small correction such as adding a missed else statement, without the platform's 'submitting too quickly' wait.",
     ["after clicking submit and spotting a missing else statement"], "inferred",
     {"basis_candidate_ids": ["G023"], "reason": "受访者在描述提交后立即补一个小修改被拒时，明确说这很烦、拖慢了他；由抱怨可正向推断他希望小修后能立即再次提交。",
      "assumptions": ["抱怨指向的是被强制的等待本身，而非他愿意接受冷却机制"]},
     [ev("DOC030:T027", "If I click submit right after that the platform doesn't allow me to do that, because it says like, you are submitting things too quickly"),
      ev("DOC030:T027", "And you need to wait for a while to submit again. So I think that's really annoying for me. So that's really slows me down")],
     "inferred", "原文没有直接提出“我要能立刻重交”，但明确说被强制等待很烦、拖慢了他，属有正面依据的推断；假设他反对的是等待本身而非别的替代方案。")

goal("G025",
     "Have the performance figure reflect the actual quality of the code, rather than degrade for identical code or only indicate that an optimal algorithm was used.",
     ["same code resubmitted two years later showed degraded performance"], "inferred",
     {"basis_candidate_ids": ["G023"], "reason": "受访者说提交后的 performance 不总是正确、同样的代码会掉分、它只说明用了最优算法而不能反映代码好坏；由此推断他希望该指标能反映真实代码质量。",
      "assumptions": ["他把该 performance 指标当作评价自己解法质量的依据，因此希望它可靠"]},
     [ev("DOC030:T027", "I find that the performance is not always correct. For example, I tried to submit the same code I coded like 2 years ago, and then the performance, like degraded for some reason. But the code is exactly the same"),
      ev("DOC030:T027", "it really does not reflect how well my code is. It just tells me that I am using the optimal algorithm")],
     "inferred", "原文是对指标失真的抱怨与判断，没有直接提出要求；但其价值取向（应反映代码质量）表述明确，属有依据的推断。未声称具体指标定义或阈值。")

goal("G026",
     "Measure his skill progress over time by timing each solve with the platform timer against his own target times (about 20 to 30 minutes for medium and 20 to 40 minutes for hard problems).",
     ["timer on the problem page, started and stopped manually"], "explicit", None,
     [ev("DOC030:T029", "I usually just time myself on how long it takes for me to solve like a problem again for meeting problem. I'm targeting 20 to 30"),
      ev("DOC030:T029", "So the timer thing is really helpful. If I want to measure my skills")],
     "direct", "原句明确以计时对比自设目标来衡量技能；与 G017 的练习时间目标区分在“测量进度”这一动作。")

goal("G027",
     "Have more test cases provided from the start of a question, so that they cover the cases he should care about and he can code toward them and infer what is missing.",
     ["currently only one to three test cases are given", "must submit to discover a failing case"], "explicit", None,
     [ev("DOC030:T031", "I really want it to add more test cases, because usually this, they just give us like one to 3 test case, and sometimes the test case it it's not really cover, like all the things you should care for"),
      ev("DOC030:T031", "So I really want it to add more tests like from the start. So we can code towards so we can infer what is missing from those test cases")],
     "direct", "原句明确“I really want it to add more test cases”，并给出原因与期望效果；对象为平台，未替其指定实现方式。")

goal("G028",
     "Let other users add their own test cases to a question's existing test cases, so that he can use them as a reference for whether he is on the right track.",
     ["user-contributed test cases on top of the official ones"], "explicit", None,
     [ev("DOC030:T031", "allow other users to add their custom at their test cases to the existing test case, so we can use them as a reference on whether or not. We are on the right track when we are coding")],
     "direct", "原句明确希望允许他人补充自定义测试用例，并说明用途（判断思路是否正确）。")

goal("G029",
     "Have the platform propose and display a recommended solving time for each question, so that he can see which questions are expected to take longer or shorter.",
     ["his own 20-30 minute target is only personal", "edge cases make some medium questions slower than hard ones"], "explicit", None,
     [ev("DOC030:T031", "I also wanted to provide, like approximately, how much time we would need to take to solve for solve a question"),
      ev("DOC030:T031", "So I really think it's helpful for them to propose like a recommended time for solving a question")],
     "direct", "原句明确希望平台给出每题的推荐用时并显示，理由是便于判断哪些题该更快/更慢；与 G017 的自设目标区分。")

goal("G030",
     "Track all the questions he has done and the total count, as a way to see his improvement over time.",
     ["about 200 questions completed so far"], "explicit", None,
     [ev("DOC030:T033", "So I can like literally see my improvements over time, and it also have a feature to to track all the questions I did, and how many questions I did"),
      ev("DOC030:T033", "I have, like 200 questions done like it really gives me confidence")],
     "direct", "原句明确以记录题量与完成数来看进步，并说明其带来的信心；属现状能力被正面使用，保留为维持/使用意图。")

goal("G031",
     "Be more confident and less nervous when answering questions in job interviews.",
     ["job interview"], "explicit", None,
     [ev("DOC030:T033", "So in my job interview I can be more confident and not be so nervous when I am answering questions")],
     "direct", "原句明确练题带来的结果是在面试中更自信、不那么紧张；状态型结果保留。")

goal("G032",
     "Practice the weekly-contest questions, which are worded differently from commonly practiced questions, without entering the live contest, in order to gain the reading skill of transforming a new problem statement into a pattern he has practiced before.",
     ["contest problems are worded differently", "does not join the live contest: fixed Sunday time and a stressful contest environment"], "explicit", None,
     [ev("DOC030:T035", "the questions from the weekly contest. They are they are worded differently than what's being commonly practiced by people"),
      ev("DOC030:T035", "It helps me to gain the reading skills, to transform, like a new set, a new set of questions and then transform it to something that I practiced before"),
      ev("DOC030:T037", "I just pick the problem from the weekly contest, and I don't like enter the contest myself, because they have a specific time")],
     "direct", "T035 说明练周赛题及其阅读/转化收益，T037 说明只取题不参赛及原因；两轮指同一动作，合并为一个目标并把“不参赛”保留为条件/方式。")

goal("G033",
     "Use whether he can solve the weekly-contest questions as another metric to evaluate his coding skill.",
     [], "explicit", None,
     [ev("DOC030:T035", "It's just really a another metric that I use to evaluate my coding skills. Whether or not I can do the weekly contest questions")],
     "direct", "原句明确把能否做出周赛题当作评估编程能力的另一项指标；与 G032 的练习动作区分。")

print("quote errors:", len(errors))
for e in errors:
    print("  ", e)

SPEC = {
    "document_id": "DOC030",
    "raw_candidates": RAW,
    "goals": GOALS,
    "review_questions": [],
    "limitations": [],
    "ledger": {},
    "decisions": {"relations": [], "groups": [], "questions": [], "reassessments": []},
}

# 仅在无引用错误时落盘，避免把坏引用写入 spec
if errors:
    raise SystemExit("存在 quote 不匹配，先修正")

(BASE / "spec.partial.json").write_text(json.dumps(SPEC, ensure_ascii=False, indent=2), encoding="utf-8")
print("candidates:", len(RAW), "goals:", len(GOALS))
