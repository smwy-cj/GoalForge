import json
from pathlib import Path
B=Path(__file__).resolve().parents[1]
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def write(p,x):
 with p.open('x',encoding='utf-8',newline='\n') as f: json.dump(x,f,ensure_ascii=False,indent=2); f.write('\n')
w=read(B/'prepared/source-windows.json')['windows']
raw=read(B/'work/raw-candidates-template.json')
spec=[
(9,'Watch Netflix content for entertainment.'),(9,'Watch Netflix content for information and learning.'),
(13,'Receive a large selection of quality content personalized to my needs and current mood.'),
(13,'Start watching a movie conveniently with few button clicks, including during meals.'),
(17,'Filter available content by TV shows, movies, or new and popular content.'),
(17,'Save shows and movies in My List to watch when I have time later.'),
(17,'Search for a specific movie or show title.'),
(17,'Resume unfinished shows or movies quickly from where I left off using Continue Watching.'),
(17,'See completed episode progress and the current timestamp before resuming.'),
(17,'Choose content from personalized genre carousels according to my current mood.'),
(21,'Choose among multiple similar shows through the More Like This recommendations.'),
(25,'Find the platform carrying a saved show when it is no longer available on Netflix.'),
(29,'Receive recommendations of titles in My List about one month before their removal, with notice that they may become unavailable.'),
(29,'Prioritize and watch desired titles before they leave Netflix.'),
(29,'Avoid spending extra on other streaming subscriptions to watch titles recently available on Netflix.'),
(33,'When undecided, preview a show through two or three minute clips on YouTube to decide whether it suits me.'),
(33,'Try shows through a Netflix recommendation carousel of selected two or three minute clips across diverse genres.'),
(33,'Start the selected show directly through a play option alongside its preview clip.'),
(35,'Play an approximately two minute show preview by hovering over a carousel banner, as a possible interaction.'),
(37,'Keep undecided viewers on Netflix rather than losing them to YouTube.'),
(41,'Refine the small bugs in Netflix, without treating them as major reasons to switch platforms.'),
(43,'Find recommendations suited to a personal occasion and shared viewing, such as watching with my mother on Mother’s Day.'),
(47,'Maintain a stable, consistently useful recommendation engine over time.'),
(47,'Keep the Netflix experience familiar over time.'),
(53,'Possibly try Netflix games occasionally when I find them colorful and interesting.')]
raw['candidates']=[]
for i,(turn,statement) in enumerate(spec,1):
 sid=f'DOC029:T{turn:03d}'; win=next(x for x in w if sid in x['source_ids']); seg=next(s for s in win['segments'] if s['source_id']==sid)
 raw['candidates'].append(dict(candidate_id=f'C{i:03d}',statement=statement,actor='Stakeholder',modality='reported valued use or suggested improvement; tentative wording retained',context=[],origin='explicit',pass_id='P1',window_ids=[win['window_id']],evidence_candidates=[dict(source_id=sid,quote=seg['text'],role='basis',start_char=seg['start_char'],end_char=seg['end_char'])]))
write(B/'work/raw-candidates.json',raw)
