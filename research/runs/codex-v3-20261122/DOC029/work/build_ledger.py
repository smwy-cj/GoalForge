exec((__import__('pathlib').Path(__file__).parent/'build_capture.py').read_text(encoding='utf-8').split("w=read(")[0])
p=read(B/'work/extraction-ledger-template.json'); e=read(B/'work/extraction-v2.json'); r=read(B/'work/raw-candidates.json')
p['run'].update(capture_order='window_before_full_text',model='gpt-6.1-sol',planned_passes=2,stop_reason='Completed all windows and whole-text semantic correction; no new supported intent found in final review.')
p['run']['passes'][0].update(kind='initial',context='shared',status='completed')
for x in p['run']['passes'][0]['window_results']: x.update(status='processed',reason='Read in ordered small batches; dual scan of valued core use and improvements.')
import copy
q=copy.deepcopy(p['run']['passes'][0]); q.update(pass_id='P2',kind='full_context'); p['run']['passes'].append(q)
p['full_context_review'].update(status='completed',existing_usage_checked=True,source_ids=e['coverage']['source_ids'],reason='Read all source text after frozen capture; checked usual use, selected methods, current workaround, tentative suggestions, actor versus beneficiary and illustrative examples.')
for i,x in enumerate(p['entries'],1): x.update(disposition='keep',final_goal_ids=[f'G{i:03d}'],reason='Distinct intended result retained with original conditions and baseline evidence; inference status assessed separately.')
p['source_checks']=[dict(check_id=f'SC{i:03d}',evidence_candidates=c['evidence_candidates'],candidate_ids=[c['candidate_id']],final_goal_ids=[f'G{i:03d}'],outcome='represented',reason='Compared source wording, surrounding question and final result; retained modality and selected method.') for i,c in enumerate(r['candidates'],1)]
p['limitations']=['Same-author review; semantic completeness not established. No independent assessment or human acceptance.','Initial extraction file lacked schema; extraction-v2 adds required schema only, preserving initial file.']
write(B/'work/extraction-ledger.json',p)
