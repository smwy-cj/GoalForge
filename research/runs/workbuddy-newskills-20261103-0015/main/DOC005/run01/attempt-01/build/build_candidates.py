import json, os, sys

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
src = json.load(open(os.path.join(BASE, 'source/DOC005.json'), encoding='utf-8'))
turns = {t['source_id']: t['text'] for t in src['turns']}
order = [t['source_id'] for t in src['turns']]
win = json.load(open(os.path.join(BASE, 'work/source-windows.json'), encoding='utf-8'))
wins = win['windows']

def windows_for(sid):
    return [w['window_id'] for w in wins if sid in w['source_ids']]

def ev(sid, q, role='basis'):
    t = turns[sid]
    c = t.count(q)
    if c != 1:
        print('QUOTE_PROBLEM', sid, c, repr(q[:60]))
    return {'source_id': sid, 'quote': q, 'role': role}

cands = []
def C(cid, statement, actor, modality, context, origin, sid_qs, note=''):
    evs = [ev(*x) for x in sid_qs]
    wids = []
    for s, *_ in sid_qs:
        for w in windows_for(s):
            if w not in wids:
                wids.append(w)
    cands.append({'candidate_id': cid, 'statement': statement, 'actor': actor,
                  'modality': modality, 'context': context, 'origin': origin,
                  'pass_id': 'P1', 'window_ids': wids, 'evidence': evs})

S = 'Stakeholder'
C('C001', 'Listen to music almost all the time while awake, though not every moment.',
  S, 'self-rating, reported as stable since age 13-14', [], 'explicit',
  [('DOC005:T007', "Music almost all the time, but not every moment. I'm awake.")])
C('C002', 'Still keep something playing in the background during exams or peak-stress periods, when the listening rating drops to 3 or 2.',
  S, 'must ("I still need")', ['during exams or peak stress schedules'], 'explicit',
  [('DOC005:T011', "Obviously, when there are exams or peak stress schedules, maybe drops to a 3 or a 2. I still need to have something playing in the background at all.")])
C('C003', 'Use music playing in the background to be distracted from the stress of the real world and to feel that life is happening rather than it being the end of the world.',
  S, 'reflective statement of purpose', [], 'explicit',
  [('DOC005:T013', 'I think it kind of distracts me from the stress of the real world.'),
   ('DOC005:T013', "My life is happening. It's not the end of the world.")])
C('C004', 'Listen to a very wide range of genres, alternating mostly between K-pop and R&B.',
  S, 'preference', [], 'explicit',
  [('DOC005:T019', 'I like K-pop. I like R and B. Those are my 2, I alternate between one of the 2, but basically all the other genres as well.')])
C('C005', 'Genre taste has evolved from teenage angst and pop toward hip hop, R&B and roughly rock or grunge.',
  S, 'historical account, hedged ("approximately")', [], 'explicit',
  [('DOC005:T023', "it's more of rock or grunge. I would say I might be, but approximately.")])
C('C006', 'Open the app, go to the playlist section, pick the repeat playlist for the current mood, then shuffle it and repeat once the whole playlist ends.',
  S, 'routine description', ['most-used repeat playlist'], 'explicit',
  [('DOC005:T027', "so it's basically open the app go to the playlist section."),
   ('DOC005:T027', 'I put it on shuffle. and then I put it on a repeat once the entire playlist is over.')])
C('C007', 'Use Spotify for about 95% of streaming and YouTube Music for about 5% when a specific mix is not available on Spotify.',
  S, 'reported current practice', ['about 5% of listening'], 'explicit',
  [('DOC005:T031', "Sometimes spotify don't have specific mixes that maybe I find on the Internet or something."),
   ('DOC005:T031', 'around 95% is spotify. while around 5% is Youtube music.')])
C('C008', 'When feeling a particular emotion, search by that emotion or by keywords for a public playlist and play it to match the feeling.',
  S, 'need ("I need some songs")', ['about 15% of usage'], 'explicit',
  [('DOC005:T033', "when I'm feeling a particular way. And then I need some songs to find exactly what I'm feeling."),
   ('DOC005:T033', 'I search for either the emotion that I\'m feeling or keywords that I feel like someone might have already created a public playlist, too.')])
C('C009', 'Find songs that match a vision in mind (for dance or shopping) by searching popular keywords across playlists and listening through until inspiration strikes.',
  S, 'need ("I want to find songs")', ['as a dancer and someone who enjoys shopping'], 'explicit',
  [('DOC005:T033', 'I want to find songs to match the vision I have in my mind. I try to go through different playlists and songs via search with popular keywords, and then I find them, and just listen through and see if inspiration strikes with any one of them.')])
C('C010', 'Roughly once a year, check out a playlist that someone asks to check and add or like, though this is done rarely.',
  S, 'uncertain frequency, hedged ("maybe once a year", "not sure if this applies")', ['occasional social request'], 'unknown',
  [('DOC005:T035', "I'm not sure if this applies, but when it creates a playlist, this happens like maybe once a year like, please go check my playlist, please go add it like it, or all of that"),
   ('DOC005:T037', "I go and check out. I don't really do that very often.")])
C('C011', 'Listen to podcasts very occasionally, about 2% of the time.',
  S, 'preference/behavior', ['very rare'], 'explicit',
  [('DOC005:T041', 'very occasionally, I try to listen to podcasts.'),
   ('DOC005:T043', '2% of the time. So it\'s very, very off.')])
C('C012', 'Start a Jam session, a capability liked as part of Spotify\'s social aspect.',
  S, 'liked capability ("really cool")', ['social aspect of the service'], 'explicit',
  [('DOC005:T047', 'Spotify has quite a few capabilities, like, you know, starting a jam.'),
   ('DOC005:T067', 'Scott also has the starter jam options, which I think is really cool')])
C('C013', 'Use the service that other people publicly say is better, with the public/social aspect as a reason for switching from Apple Music.',
  S, 'belief reported as the reason for switching', [], 'explicit',
  [('DOC005:T047', 'So the reason I started Spotify is because everyone kept saying that.')])
C('C014', 'Discover new songs by searching a song heard elsewhere, listening to it fully, then exploring the similar songs that play next and judging whether any is better or worse and whether it is the best available.',
  S, 'described practice, confirmed by the stakeholder', ['also while listening to the usual playlist'], 'explicit',
  [('DOC005:T055', 'I search for that particular song. I try to listen to it fully, and what spotify does is if I hit on next. it plays songs similar to that.'),
   ('DOC005:T057', 'Yeah, that is accurate.')])
C('C015', 'Report that no task with the streaming apps is currently blocked, unlike earlier limits on Apple Music.',
  S, 'reported current state', [], 'explicit',
  [('DOC005:T063', "I actually don't think so. I mean, there were a lot of things when I was on apple music that I wanted to, that I couldn't get done. but I think Spotify actually covers that pretty well.")])
C('C016', 'Fall asleep with the sleep timer so that playback stops at the end of the song or after 25 or 30 minutes.',
  S, 'liked capability with a use intention ("if I want... And fall asleep")', ['to fall asleep'], 'explicit',
  [('DOC005:T065', 'I like the sleep timer that spotify has it.'),
   ('DOC005:T065', 'at the end of the song music stops playing, or 30'),
   ('DOC005:T067', 'And fall asleep. I I like that.')])
C('C017', 'Create playlists that other people can view, described as easy because people use Spotify more.',
  S, 'liked current capability', ['people use Spotify more than Apple Music'], 'explicit',
  [('DOC005:T067', 'So creating a playlist for people to view is quite easy.')])
C('C018', 'Always have something playing in the background and avoid background silence, falling back to a movie, TV or radio if the streaming apps are unavailable.',
  S, 'must ("I always need", "would still need")', ['if streaming apps and YouTube are unavailable'], 'explicit',
  [('DOC005:T079', "I would still need something. So I'm someone who doesn't really do well with silence in the background."),
   ('DOC005:T079', 'But I always need something playing in the background.')])
C('C019', 'Use the "Made for you" personalized mixes (day list, sound mind, repeat rewind, daily mixes) that surface familiar and loved songs.',
  S, 'liked feature ("I really like")', [], 'explicit',
  [('DOC005:T081', 'So there is this part of it called uniquely yours. where it would have a list.'),
   ('DOC005:T081', 'it creates like unique mixes every day like daily.')])
C('C020', 'Get a much higher share of liked songs from "Made for you" mixes than from searched playlists (about 10 to 12 of 20 versus 3 of 20).',
  S, 'reported hit rate, hedged ("around")', [], 'explicit',
  [('DOC005:T085', 'with this made for you, but by spotify, I would say the chances go up to around 10 to 12 songs out of 20.')])
C('C021', 'Report satisfaction with the premium plan, judging it worth the price while others on the free plan complain about advertisements.',
  S, 'reported satisfaction, no change requested', [], 'explicit',
  [('DOC005:T089', 'I feel like it\'s worth the price.'),
   ('DOC005:T091', "But for me, I think I'm happy with what I have.")])
C('C022', 'See featured public playlists created by random people, not only curators, that get the most traction, on the home screen.',
  S, 'suggestion, soft ("would be nice", "would be cool")', [], 'explicit',
  [('DOC005:T093', 'I think it would be nice to maybe have something on the home screen, like featured playlists. which are public playlists created by random people, not just by any curators that get the most traction.'),
   ('DOC005:T095', 'I think that would have that would be cool.')])
C('C023', 'Get playlist suggestions from an algorithm that matches the stakeholder with other people listening to the same songs, as a different perspective.',
  S, 'proposal, hedged ("maybe", "not sure how much it would work")', ['stakeholder doubts effectiveness'], 'explicit',
  [('DOC005:T099', 'maybe if there is an algorithm on Spotify where. based on the playlist, I save, and I listen to if they find someone else listening to kind of the same songs. if they can suggest a playlist that they will listen to.'),
   ('DOC005:T103', 'So I think this way might be pretty cool. I\'m not sure how much it would work, though.')])
C('C024', 'Treat playlists as one of the three features without which Spotify would not be complete.',
  S, 'must-have ("without which... isn\'t complete")', [], 'explicit',
  [('DOC005:T105', 'Definitely. Playlist is one')])
C('C025', 'Treat ambient noise as one of the three features without which Spotify would not be complete.',
  S, 'must-have ("without that I don\'t think spotify would be spotify")', [], 'explicit',
  [('DOC005:T105', 'sometimes I like to listen to ambient noise, so without that I don\'t think spotify would be spotify.')])
C('C026', 'Treat "Made for you" as one of the three features without which Spotify would not be complete.',
  S, 'must-have ("most important features")', [], 'explicit',
  [('DOC005:T105', 'So those 3 things are my most important features in spotify.')])
C('C027', 'Listen to songs across film songs, Bollywood, musicals and independent artists.',
  S, 'description of content categories', [], 'explicit',
  [('DOC005:T109', 'as an Indian in Bollywood, and all of that songs from movies. I also like listening to songs, from musicals, and maybe just from independent artists.')])

print('candidates', len(cands))
json.dump(cands, open(os.path.join(BASE, 'work/raw-candidates-built.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
