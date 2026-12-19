"""Local review cycles on synthetic fixtures. No live interview data or browser required."""
import copy
import json
import re
import tempfile
import threading
import unittest
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from test_kaos_model import case, feedback as legacy_feedback, k
from test_kaos_relations import fixture, feedback
import review_workflow as wf
from serve_model import make_server


class ReviewWorkflowTests(unittest.TestCase):
    def setUp(self):
        directory = tempfile.TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.base = Path(directory.name).resolve()
        self.root = self.base/'审核 文件夹'
        data, source, judgments, decisions = fixture()
        inputs = [k.encode(data), k.encode(judgments), source, k.encode(decisions)]
        self.model = k.assemble(inputs, self.base/'inputs')
        k.package(self.model, self.base/'inputs', self.root)
        self.packet = feedback(self.model)

    def submit(self, packet=None):
        return wf.run(self.root, 'submit', dict(packet=packet or self.packet))

    def test_exact_receipt_idempotence_and_distinct_submissions(self):
        item = self.submit()
        folder = Path(item['path'])
        self.assertEqual(folder.parent, self.root/'reviews')
        self.assertEqual(item['affected'], dict(goal=[], relation=['R1'], group=['F1']))
        self.assertEqual(k.load(folder/'review-feedback.json'), self.packet)
        for name, digest in k.load(folder/'receipt.json')['files'].items():
            self.assertEqual(k.digest((folder/name).read_bytes()), digest)
        retry = self.submit(dict(self.packet, exported_at='later'))
        self.assertTrue(retry['duplicate'])
        self.assertEqual(item['time'], retry['time'])
        other = self.submit(dict(self.packet, note='补充一条'))
        self.assertNotEqual(other['id'], item['id'])
        self.assertEqual(len(wf.run(self.root,'history',{})[0]['reviews']), 2)
        self.assertFalse((self.root/'versions').exists())

    def test_parallel_retries_write_one_complete_archive(self):
        with ThreadPoolExecutor(max_workers=3) as pool:
            items = list(pool.map(lambda _: self.submit(), range(3)))
        self.assertEqual(len({x['id'] for x in items}), 1)
        self.assertEqual(len(list((self.root/'reviews').iterdir())), 1)
        self.assertEqual(sum(not x['duplicate'] for x in items), 1)

    def test_invalid_packets_and_unsafe_review_ids_cannot_create_work(self):
        for invalid in (dict(status='draft'), dict(entries=[]), dict(entries=[None]), dict(model={}),
                        dict(form_drafts={'relation:R1':self.packet['entries'][0]})):
            with self.subTest(invalid=invalid), self.assertRaises(ValueError):
                self.submit(dict(self.packet, **invalid))
        with self.assertRaises(ValueError):
            wf.run(self.root, 'prepare', {'id':'../elsewhere'})
        self.assertFalse((self.root/'reviews').exists())
        self.assertFalse((self.root/'revisions').exists())

    def test_tampered_archive_never_reused(self):
        item = self.submit()
        (Path(item['path'])/'review-summary.md').write_text('changed', encoding='utf-8')
        with self.assertRaises(ValueError):
            self.submit()
        with self.assertRaises(ValueError):
            wf.run(self.root, 'prepare', item)

    def test_reassessment_checks_draft_conflicts_and_no_overwrite(self):
        item = self.submit()
        draft = wf.run(self.root, 'prepare', item)
        original = copy.deepcopy(draft)
        with self.assertRaises(ValueError):
            wf.run(self.root, 'publish', item)
        draft['form']['dispositions'][0].update(status='addressed',reason='重读合成原文')
        wf.run(self.root,'save-draft', draft)
        with self.assertRaisesRegex(ValueError, '工作副本已更新'):
            wf.run(self.root, 'save-draft', original)
        with self.assertRaisesRegex(ValueError, '复核依据'):
            wf.run(self.root, 'publish', item)
        self.assertFalse((self.root/'versions').exists())
        draft = wf.run(self.root, 'prepare', item)
        self.assertEqual(draft['form']['dispositions'][0]['status'], 'addressed')
        draft['form']['assessments'].pop()
        with self.assertRaises(ValueError):
            wf.run(self.root, 'save-draft', draft)

    def test_two_revisions_full_lineage_and_comparison(self):
        original = {f:f.read_bytes() for f in self.root.rglob('*') if f.is_file()}
        item = self.submit()
        draft = wf.run(self.root,'prepare',item)
        form = draft['form']
        for row in form['assessments']:
            row['reason'] = '复核合成依据'
        form['explanations'][0]['rationale'] = '登记有助于申请处理，不能保证送达。'
        form['dispositions'][0].update(status='addressed', reason='已说明边界')
        receipt = wf.run(self.root, 'save-draft', draft)
        with self.assertRaises(ValueError):
            wf.run(self.root,'publish',dict(item,decision_sha256='stale'))
        result = wf.run(self.root,'publish',dict(item,decision_sha256=receipt['sha256']))
        revised = Path(result['path'])
        self.assertEqual(revised,self.root/'versions/v1.r1')
        model = wf.verified(revised)
        self.assertEqual(model['parent'],k.binding(self.model))
        self.assertEqual(model['review']['status'],'pending')
        self.assertEqual(k.load(revised/'attachments/review-feedback.json'),self.packet)
        self.assertEqual(model['goals'],self.model['goals'])
        diff = k.load(revised/'changes.json')
        self.assertEqual(len(diff['rows']),1)
        self.assertEqual(diff['rows'][0]['fields'][0]['name'],'rationale')
        self.assertIn('已说明边界',(revised/'changes.md').read_text(encoding='utf-8'))
        for action in ('prepare','publish','submit'):
            with self.assertRaisesRegex(ValueError, '历史版本'):
                wf.run(self.root,action,item)
        with self.assertRaises(ValueError):
            wf.run(revised,'submit',dict(packet=self.packet))
        follow = wf.run(revised,'submit',dict(packet=dict(feedback(model),entries=[],note='请复核范围')))
        second = wf.run(revised,'prepare',follow)
        self.assertEqual(second['form']['assessments'], [])
        latest = Path(wf.run(revised,'publish',follow)['path'])
        self.assertEqual(wf.verified(latest)['parent'], k.binding(model))
        self.assertTrue(any('请复核范围' in i['message'] for i in wf.verified(latest)['issues']))
        versions = wf.run(latest,'history',{})
        self.assertEqual([v['version'] for v in versions],['v1','v1.r1','v1.r1.r1'])
        self.assertTrue(versions[-1]['current'])
        self.assertEqual(versions[1]['based_on'],item['feedback_sha256'])
        self.assertTrue(all(file.read_bytes()==raw for file,raw in original.items()))

    def test_legacy_version_unresolved_stays_pending(self):
        model,_ = case(self.base/'old-inputs')
        root = self.base/'old'
        k.package(model,self.base/'old-inputs',root)
        item = wf.run(root,'submit',dict(packet=legacy_feedback(model)))
        draft = wf.run(root,'prepare',item)
        draft['form']['dispositions'][0].update(status='unresolved',reason='暂无额外原文')
        wf.run(root,'save-draft',draft)
        result = Path(wf.run(root,'publish',item)['path'])
        self.assertEqual(wf.verified(result)['schema_version'],k.SCHEMA)
        self.assertIn('待跟进',(result/'changes.md').read_text(encoding='utf-8'))

    def test_server_receipt_links_and_version_token(self):
        server = make_server(self.root)
        thread = threading.Thread(target=server.serve_forever,daemon=True)
        thread.start()
        self.addCleanup(thread.join,3)
        self.addCleanup(server.server_close)
        self.addCleanup(server.shutdown)
        url = 'http://127.0.0.1:'+str(server.server_port)
        def get(path):
            with urllib.request.urlopen(url+path,timeout=3) as response:
                return response.read()
        page = get('/goal-model.html').decode()
        config = json.loads(re.search(r'id="local-save-config" type="application/json">(.*?)</script>',page)[1])
        def send(token, model):
            request = urllib.request.Request(url+config['review'],headers={
                'Content-Type':'application/json','Origin':url,'X-GoalForge-Token':token},
                data=k.encode(dict(action='submit',packet=self.packet,model=model)))
            with urllib.request.urlopen(request,timeout=3) as response:
                return json.load(response)
        for token, bound in [('invalid',k.binding(self.model)),(config['token'],{})]:
            with self.assertRaises(urllib.error.HTTPError):
                send(token,bound)
        self.assertFalse((self.root/'reviews').exists())
        result = send(config['token'], k.binding(self.model))
        for name in ['review-feedback.json','revision-request.json','review-summary.md']:
            self.assertEqual(get('/reviews/'+result['id']+'/'+name),(Path(result['path'])/name).read_bytes())
        self.assertEqual(json.loads(get('/goal-model.json')),self.model)
        with self.assertRaises(urllib.error.HTTPError):
            get('/view/v1.r1/goal-model.html')


if __name__ == '__main__':
    unittest.main()
