import json
from pathlib import Path
p=Path('research/runs/codex-v3-20261122/DOC031')
w=p/'work'; s=p/'prepared'
def read(path): return json.loads(path.read_text(encoding='utf-8'))
def write(path, data):
    with path.open('x',encoding='utf-8',newline='\n') as f: json.dump(data,f,ensure_ascii=False,indent=2)
wins=read(s/'source-windows.json')['windows']
spec=[
(1,'Communicate promptly with university peers, teaching assistants and professors through Slack.',[],[(1,)]),
(2,'Look up university community members by name or sometimes surname to contact them without saving their numbers or email addresses.',[],[(7,)]),
(3,'Use Slack on a phone or laptop for immediate university communication.',[],[(7,)]),
(4,'Reach a wide audience immediately through a Slack channel.',[],[(9,)]),
(5,'Access a Slack channel’s history from before joining so earlier shared information remains available.',[],[(9,)]),
(6,'Follow what people share in Slack channels to stay informed about courses, the department, the program and campus.',[],[(9,)]),
(7,'Share documents instantly in Slack direct messages when collaborating with teammates.',[],[(11,),(13,)]),
(8,'Retrieve a specific earlier message through Slack keyword search even when there are many matches or the exact target is unclear.',[],[(19,)]),
(9,'Make it easier to start audio calls from Slack, especially in groups.',[],[(21,),(27,)]),
(10,'Make it easier to start video calls from Slack, especially in groups.',[],[(21,),(27,)]),
(11,'Quickly open a standard email app from Slack to email the intended contact when formal communication is expected, such as with a teaching assistant or professor.',[],[(27,)]),
(12,'Navigate Slack easily when its browser window is narrowed to sit beside other windows.',[],[(31,)]),
]
# Bind window-local observations separately. Key context is expressed in the candidate statement.
if __name__=='__main__':
    obj=read(w/'raw-candidates-template.json')
    for win in wins:
        segments={int(seg['source_id'].split('T')[-1]):seg for seg in win['segments'] if seg['speaker']=='Stakeholder'}
        for gid,stmt,ctx,keys in spec:
            turns=[int(k[0]) for k in keys if k[0] in segments]
            if gid==1: turns=[i for i in (1,5,7,25) if i in segments]
            if gid==2 and 29 in segments: turns.append(29)
            if gid==7 and 17 in segments: turns.append(17)
            if not turns: continue
            origin='inferred' if gid in (1,2,3,4,5,6,7,8) else 'explicit'
            ev=[{key:segments[i][key] for key in ('source_id','start_char','end_char')}|{'quote':segments[i]['text'],'role':'basis'} for i in turns]
            obj['candidates'].append(dict(candidate_id=f'C{len(obj["candidates"])+1:03}',statement=stmt,actor='University student',modality='Recurring use or valued capability' if gid<=7 else 'Difficulty' if gid==8 else 'Requested improvement',context=ctx,origin=origin,pass_id='P1',window_ids=[win['window_id']],evidence_candidates=ev))
    write(w/'raw-candidates.json',obj)
