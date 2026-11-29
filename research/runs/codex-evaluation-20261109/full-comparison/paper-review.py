"""Codex manual rejudgment of RQ2's 157 machine rows on the same 249 references.
Maps below are explicit judgments; author links are retained separately, never used as scores.
"""
from pathlib import Path
import json,re
from collections import Counter
O=Path(__file__).resolve().parent
# G1..Gn then A1..An, numeric order. token = score:machine ids, '-' absent.
D={
'DOC003':'1:1 2:1,5 2:1,8 2:10 - 1:8 - 2:8 2:8 2:8 1:8 1:1 - 2:7 1:8 - - - 2:8,10 2:11 2:10 1:11 2:11 1:11 2:11',
'DOC005':'2:2 2:5 1:5 1:8 1:10,11 - 1:6 2:5 2:6 2:8 - - - 1:1 - - - 1:12 2:1',
'DOC006':'2:1 - 2:7 2:2 1:2 1:7 - - - 1:8 2:5,6 - - 1:7 2:9 1:1 2:4 1:5 1:2,7 - - - - 1:6 -',
'DOC010':'2:3 1:3 1:3 1:3 1:4 2:4,6 2:1 - - - 2:4 1:5 2:1,2 - - 2:1,2 2:1 - 1:4 2:1 2:2,3 2:5 1:4,5,6 - 1:2 1:3 - - 1:3',
'DOC013':'2:3 2:4 2:5 1:9 1:11 2:3,4 2:4 1:5 1:9 1:11',
'DOC014':'2:1,2,3 2:4,5 1:7 2:9,10,11 - 2:1,4,6 - - 2:14 1:7 2:2,3 1:10 - - 2:13 2:12 1:14 - - -',
'DOC017':'1:1,8,9 2:8,9 1:6,11 - 2:13 2:12 - 2:8,9 2:8,9 1:5 2:2,3,4 1:7 1:11 - 1:13 - 1:12 2:2,3 - 1:7,10 -',
'DOC018':'- - 1:2 1:5 1:5 2:3 2:7 1:4 2:6 - - 1:4',
'DOC023':'2:1 - 2:2 - 1:3,4,5 2:3,6 1:5,6',
'DOC025':'2:3,7 2:1,4 2:2 2:5,13,14,15 2:17,18 1:6,7,19 1:13,14,15 2:12 1:4,10,11 2:11 2:16 2:17,18',
'DOC028':'2:2,3 2:5 2:4,14 2:7,8 - 2:13 2:1 2:2,8,9 2:5 2:6,9 2:4 2:8 1:6,12 2:11 - 1:3,4',
'DOC029':'- 1:2 1:3 - - 2:2,3 2:3 1:2 - - - 1:1',
'DOC030':'2:1,6 - 1:1 2:4 1:8 1:9 2:3 - 2:3,4 1:2 2:1,3,4 1:4,5 1:7,8 1:8,9 - 1:9 -',
'DOC031':'1:1 1:2 2:4 2:5 - 2:1 2:3 1:4 1:5',
'DOC032':'- 2:1 - 2:3 - 2:2 2:2 2:3 2:4 2:4 2:5 2:5 2:6 2:6 2:7'
}
NOTES={
'DOC003':'price/seating不完整表达时间约束；search flights over time不穷尽输入字段与过滤器；按价格比较有明确文字。',
'DOC005':'effectively使用应用不完整承接shuffle、jam、repeat等选定动作；听歌也不自动表达睡眠目的。',
'DOC006':'M8不出售数据不完整承接容忍损害/法律应对；M5/M6未表达具体区域类别；未表达隐私政策查看。',
'DOC010':'实时更新不完整表达语音助手和失败转应用；一般预测不等于整周或旅行每天查询；保留参考本身过强限定。',
'DOC013':'various playback controls只部分承接人工列举具体控件，订阅不完整承接观看清单；上传缺标题语言。',
'DOC014':'notice event不完整承接安全资源与官方建议；温度查询不表达Google进入和小时明细；无雷达目标。',
'DOC017':'缺AI边界、书签、内推、移动通知、资料转移等；profile与技能匹配不完整覆盖签证等资格。',
'DOC018':'下载PDF不等于一键导出；consolidation不等于课后永久个人库；没有免费或Canvas集成明确目标。',
'DOC023':'发邀请和查询筛选有，未表达简历曝光、活跃信号及接受后的聊天；复合流程计部分。',
'DOC025':'宏观目的多数有，复杂操作缺关键词地点/保存搜索开关等，不能用作者整项对应直接计完整。',
'DOC028':'社区讨论未明确评论回复操作；没有强审核或有条件premium；主动/空闲模式关系仅部分表达。',
'DOC029':'三个目标只覆盖下架提醒和预览；不包含一般个性化、续看、保存清单和跨平台成本。',
'DOC030':'工作技能不是中学竞赛升学；计时不包含数量记录；竞赛式时间压力与本人避开实时竞赛不同。',
'DOC031':'即时沟通缺无需保存联系方式；广播触达不等于查看校园讨论；分享文件不含选择附件完整动作。',
'DOC032':'没有联系人查询或同事发消息；多个参考条目重复；新手机迁移是已有痛点，按内容仍对应。'
}
refs=json.loads((O/'formal-all-judgments.json').read_text(encoding='utf-8'))
items=json.loads((O/'rq2-items.json').read_text(encoding='utf-8'));out=[]
for doc,tokens in D.items():
 rr=sorted((r for r in refs if r['document']==doc),key=lambda r:(r['reference_id'][0]!='G',int(r['reference_id'][1:])))
 tt=tokens.split();assert len(rr)==len(tt),(doc,len(rr),len(tt))
 machines={r['id']:r for r in items if r['document']==doc and r['kind']=='paper_machine'}
 for r,t in zip(rr,tt):
  score=0 if t=='-' else int(t[0]);ids=[] if t=='-' else ['M'+n for n in t.split(':')[1].split(',')]
  assert all(i in machines for i in ids)
  out.append({'document':doc,'reference_id':r['reference_id'],'reference_text':r['reference_text'],'score':score,'machine_ids':ids,'machine_texts':[machines[i]['text'] for i in ids],'reference_status':r['reference_status'],'rationale':NOTES[doc],'author_linked_by':[m['id'] for m in machines.values() if r['reference_id'] in re.findall(r'[GA]\d+',m['paper_mapping'])],'reviewer':'Codex posterior nonblind','scope':'157 RQ2 machine rows, not 1600 summarized goals'})
assert len(out)==249
summary={}
for name,rs in [('all',out),('supported_only',[r for r in out if r['reference_status']=='supported'])]:
 c=Counter(r['score'] for r in rs);summary[name]={'n':len(rs),'full':c[2],'partial':c[1],'absent':c[0],'full_rate':c[2]/len(rs)}
for name,data in [('paper-rejudgments.json',out),('paper-rejudgment-summary.json',summary)]: (O/name).write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False))
