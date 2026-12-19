"""A readable display must remain a separate, versioned view of a checked model."""
import copy
import json
import re
import subprocess
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

from test_kaos_relations import author_presentation, feedback, fixture, k
import goal_presentation as gp
import review_workflow as wf


class PresentationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.base = Path(temp.name).resolve()
        self.root = self.base/'delivery'
        data, source, j, d = fixture()
        self.model = k.assemble([k.encode(data), k.encode(j), source, k.encode(d)], self.base/'assembled')
        self.spec = author_presentation(gp.template(self.model))

    def test_templates_distinguish_user_business_and_unstated_purpose(self):
        goals = self.spec['goals']
        goals['G1'].update(audience='business',role='业务部门',scene='处理申请',value='向申请人反馈登记结果')
        goals['G3'].update(scene='办理申请',criterion='有效回执已送达')
        goals['G5'].update(role='',audience='neutral')
        view = gp.render(self.model,self.spec)
        self.assertEqual(view['G1']['description'],'在处理申请时，业务部门希望完成有效申请登记与回执送达，以便向申请人反馈登记结果。')
        self.assertEqual(view['G1']['label'],'业务需求')
        self.assertEqual(view['G3']['description'],'作为用户，我希望在办理申请时收到有效回执。')
        self.assertEqual(view['G5']['description'],'收到短信回执。')
        self.assertIn('有效回执已送达',k.markdown(self.model,display=view))

    def test_consistent_html_markdown_diagrams_and_unchanged_model(self):
        original = copy.deepcopy(self.model)
        k.package(self.model,self.base/'assembled',self.root,with_svg=True,presentation=self.spec)
        self.assertEqual(wf.verified(self.root),original)
        self.assertEqual(k.binding(self.model),k.binding(original))
        self.assertEqual(k.load(self.root/gp.FILENAME),self.spec)
        html = (self.root/'goal-model.html').read_text(encoding='utf8')
        data = json.loads(re.search(r'<script[^>]*id="payload"[^>]*>(.*?)</script>',html,re.S).group(1))
        self.assertEqual(data['model'],original)
        self.assertEqual(data['display'],gp.render(original,self.spec))
        self.assertEqual(data['markdown'],(self.root/'goal-model.md').read_text(encoding='utf8'))
        self.assertIn('有效申请得到登记，并收到有效回执',data['markdown'])
        for key in ['svg','compact_svg','relations_svg','compact_relations_svg']:
            root = ET.fromstring(data[key])
            text = ''.join(t.text or '' for t in root.iter('{http://www.w3.org/2000/svg}text'))
            for gid in ['G1','G2']:
                self.assertIn(data['display'][gid]['title'],text, key)
                self.assertIn(data['display'][gid]['title'],data['markdown'])
        self.assertIn('AND',data['svg'])
        self.assertIn('OR',data['svg'])

    def test_title_integrity_and_basis(self):
        for bad in [dict(verb='希望'),dict(object=''),dict(object='字'*25),dict(object='无效，以便…'),
                    dict(role=''),dict(criterion='A\nB'),dict(result='我希望获批'),dict(basis='old'),
                    dict(audience='actor'),dict(extra='bad'),dict(verb='收到',object='邮件回执')]:
            spec = copy.deepcopy(self.spec)
            spec['goals']['G1'].update(bad)
            with self.subTest(bad=bad),self.assertRaises(ValueError):
                gp.render(self.model,spec)
        del self.spec['goals']['G3']
        with self.assertRaises(ValueError):
            k.package(self.model,self.base/'assembled',self.root,presentation=self.spec)
        self.assertFalse(self.root.exists())

    def test_chinese_line_breaks_preserve_qualifiers_and_word_boundaries(self):
        for title, first in [('筛选有同校经历的目标公司现任员工','筛选有同校经历的'),
                             ('继续用公司名和校名查找内推人选','继续用公司名和校名')]:
            lines = k.diagram_rows(title,25)
            self.assertEqual(lines[0],first)
            self.assertEqual(''.join(lines),title)

    def test_review_summary_names_the_goal_without_altering_the_packet(self):
        k.package(self.model,self.base/'assembled',self.root,presentation=self.spec)
        packet = feedback(self.model,'goal','G1')
        item = wf.run(self.root,'submit',dict(packet=packet))
        archive = Path(item['path'])
        self.assertIn('完成有效申请登记与回执送达',(archive/'review-summary.md').read_text(encoding='utf8'))
        self.assertEqual(k.load(archive/'review-feedback.json'),packet)

    def test_reuse_rechecks_actual_goal_and_evidence(self):
        for change in ('goal','evidence'):
            revised = copy.deepcopy(self.model)
            if change=='goal':
                revised['goals'][0]['conditions'].append('新增条件')
            else:
                ref = revised['goals'][0]['evidence_ids'][0]
                next(e for e in revised['evidence_index'] if e['evidence_id']==ref)['quote'] += '变更'
            with self.subTest(change=change),self.assertRaisesRegex(ValueError,'G1'):
                gp.render(revised,self.spec)
            fresh = gp.template(revised,self.spec)
            self.assertNotEqual(fresh['goals']['G1']['basis'],self.spec['goals']['G1']['basis'])
            self.assertEqual(fresh['goals']['G4'],self.spec['goals']['G4'])

    def test_review_preserves_old_copy_and_compares_display_only_changes(self):
        k.package(self.model,self.base/'assembled',self.root,presentation=self.spec)
        item = wf.run(self.root,'submit',dict(packet=dict(feedback(self.model),entries=[],note='核对措辞')))
        path = Path(wf.run(self.root,'prepare',item)['path'])/gp.FILENAME
        updated = k.load(path)
        self.assertEqual(updated,self.spec)
        path.unlink()
        with self.assertRaisesRegex(ValueError,'目标表述'):
            wf.run(self.root,'publish',item)
        updated['goals']['G2'].update(verb='确保',object='有效申请完整登记')
        path.write_bytes(k.encode(updated))
        new = Path(wf.run(self.root,'publish',item)['path'])
        self.assertEqual(wf.verified(new)['goals'],self.model['goals'])
        self.assertEqual(k.load(self.root/gp.FILENAME),self.spec)
        self.assertEqual(k.load(new/gp.FILENAME),updated)
        diff = k.load(new/'changes.json')
        change, = [item for item in diff['rows'] if item['kind']=='goal']
        self.assertEqual(change['label'],'目标展示文字')
        self.assertEqual(change['fields'][0]['after'],'确保有效申请完整登记')
        k.package(k.load(new/'goal-model.json'),new,self.base/'again')
        self.assertEqual(k.load(self.base/'again/changes.json'),diff)

    def test_cli_requires_filled_v2_display_before_delivery(self):
        report = self.base/'report.json'
        report.write_bytes(k.encode(k.inspect(self.model,self.base/'assembled')))
        for spec in (None, gp.template(self.model)):
            if spec:
                (self.base/'assembled'/gp.FILENAME).write_bytes(k.encode(spec))
            result = subprocess.run([sys.executable,'-X','utf8',k.__file__,'finalize',
                                     self.base/'assembled/model-input.json',report,self.root],
                                    capture_output=True,timeout=15)
            self.assertNotEqual(result.returncode,0)
            self.assertIn('目标' if spec is None else 'G1',result.stderr.decode('utf8'))
            self.assertFalse(self.root.exists())
