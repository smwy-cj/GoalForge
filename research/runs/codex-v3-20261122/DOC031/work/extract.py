from capture import *
raw=read(w/'raw-candidates.json')['candidates']
base=read(s/'source-input.json')
base['conversion']['canonical_text_path']='source.txt'
goal=[]
why=[
'Repeated daily use and continued use for fast university communication imply maintaining this purpose.',
'Name-based lookup is explicitly valued as a quick way to contact university members without storing details; continued availability is inferred.',
'The student values immediate contact on both a phone and a laptop, supporting preservation of both access paths.',
'The student values the channel route for reaching many people quickly; that routine capability is worth maintaining.',
'The acknowledged advantage of accessing older channel information when joining supports preserving it.',
'Following discussions and updates on these topics expresses the information purpose for which channels are valued.',
'Routine direct-message sharing with teammates and the emphasis on immediacy support preserving this collaboration capability.',
'The student already searches by keywords to recover specific past messages and reports failing to find them easily amid excessive matches. Improved retrieval is inferred, without prescribing filters.',
'The student requests easier access to the existing call feature, names audio calls and emphasizes groups; phone calls are a workaround when a number is available.',
'The student requests easier access to the existing call feature, names video calls and emphasizes groups in the improvement discussion.',
'The student explicitly requests immediate navigation to a standard email app to contact the intended person for situations where email is expected.',
'The student explicitly identifies navigation of a narrowed browser window as an area for improvement during side-by-side use.'
]
def ev(turn, role='context'):
    ref=next(seg for win in wins for seg in win['segments'] if seg['source_id']==f'DOC031:T{turn:03}')
    return {key:ref[key] for key in ('source_id','start_char','end_char')}|dict(quote=ref['text'],role=role)
for i,stmt,ctx,_ in spec:
    cs=[c for c in raw if c['statement']==stmt]
    evs={e['source_id']:e for c in cs for e in c['evidence_candidates']}
    if i==9: evs['DOC031:T023']=ev(23)
    c=cs[0]
    inferred=c['origin']=='inferred'
    inference=dict(basis_candidate_ids=[],reason=why[i-1],assumptions=['The student wants to preserve the capability they value.'] if i<8 else ['A difficulty in locating a desired message indicates a wish for easier retrieval.']) if inferred else None
    goal.append(dict(candidate_id=f'G{i:03}',statement=stmt,actor=c['actor'],origin=c['origin'],context=ctx,evidence_candidates=list(evs.values()),inference=inference,review_status='pending'))
write(w/'extraction.json',base|dict(schema_version='goalforge-extraction-3',status='completed',candidates=goal,review_questions=[],limitations=['Single interview. The supplied transcript is the full analysis scope. No independent audio verification.']))
