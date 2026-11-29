exec((__import__('pathlib').Path(__file__).parent/'build_capture.py').read_text(encoding='utf-8').split("w=read(")[0])
p=read(B/'prepared/source-input.json'); raw=read(B/'work/raw-candidates.json')
p.update(status='completed',candidates=[],review_questions=[],limitations=['Single supplied interview; no independent semantic review or formal proof. Transcript wording and encoding artifacts preserved.'])
inferred={1,2,3,4,5,6,7,8,9,10,11,12,21,22,23,24}
for i,c in enumerate(raw['candidates'],1):
 g={k:c[k] for k in ['statement','actor','context','origin','evidence_candidates']}; g['candidate_id']=f'G{i:03d}'; g['origin']='inferred' if i in inferred else 'explicit'; g['review_status']='pending'
 g['inference']=dict(basis_candidate_ids=[],reason='Repeated use, explicit praise or a reported obstacle provides positive evidence for preserving/improving this result.',assumptions=['The valued use or difficulty indicates a desired result; no implementation responsibility is inferred.']) if i in inferred else None
 if i==12: g['context']=['Inferred from difficulty locating removed saved content; no automatic cross-platform integration is asserted.']
 if i==16: g['context']=['Current workaround when Netflix does not provide the desired preview; separate from the proposed Netflix feature.']
 if i==20: g['context']=['Stakeholder prediction of retention benefit, not an empirically established effect.']
 if i==22: g['context']=['Mother’s Day is an illustrative valued experience; no automatic knowledge of family relationships is asserted.']
 if i==25: g['context']=['Tentative personal intention; no claim of prior game use or guaranteed future adoption.']
 p['candidates'].append(g)
write(B/'work/extraction.json',p)
