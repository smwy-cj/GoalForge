import json
from pathlib import Path
P=Path('research/runs/codex-v3-20261122/DOC025')
def read(p): return json.loads(p.read_text(encoding='utf-8'))
def write(p,d):
 with p.open('x',encoding='utf-8',newline='\n') as f: json.dump(d,f,ensure_ascii=False,indent=2); f.write('\n')
w=read(P/'prepared/source-windows.json'); raw=read(P/'work/raw-candidates-template.json')
spec=[
(3,'通过 LinkedIn 扩展职业人脉','explicit'),
(3,'通过 LinkedIn 了解行业动态','explicit'),
(3,'浏览职位发布及应用推荐的职位','explicit'),
(3,'查看人脉发布的动态','explicit'),
(5,'按关键词、地点及适用筛选条件查找感兴趣的职位','explicit'),
(5,'通过 Easy Apply 自动使用 LinkedIn 资料提交职位申请以节省时间','explicit'),
(7,'浏览包含人脉、关注公司、推荐及已加入群组动态的信息流','explicit'),
(7,'对感兴趣的信息流帖子点赞','explicit'),
(7,'对感兴趣的信息流帖子发表评论','explicit'),
(11,'按姓名找到希望建立联系的人的个人资料','explicit'),
(11,'向希望联系的人发送可附个人留言的连接请求','explicit'),
(11,'查看基于个人资料和人脉推荐的群组','explicit'),
(11,'加入看起来活跃且相关的群组','explicit'),
(11,'加入群组后查看群组帖子','explicit'),
(11,'与同一群组中的人建立联系','explicit'),
(13,'开启已设置职位搜索的提醒后接收推荐职位通知','explicit'),
(15,'按每个已保存职位筛选条件设置每日或每周的提醒频率','explicit'),
(15,'设置职位提醒的通知类型','explicit'),
(17,'访问已保存的职位列表','explicit'),
(17,'查看进行中、已申请或已归档等类别的职位','inferred'),
(19,'编辑并保存个人资料的相关栏目','explicit'),
(19,'将简历上传到 LinkedIn','inferred'),
(19,'在个人资料中标示求职状态并设置求职偏好','explicit'),
(21,'按特定技能或技术筛选包含所需软件或编程语言的职位','explicit'),
(21,'改善与网络外且隐私设置严格的人建立联系时的受阻状况','inferred')]
for i,(turn,statement,origin) in enumerate(spec,1):
 sid=f'DOC025:T{turn:03}'; wins=[a for a in w['windows'] if sid in a['source_ids']]; s=next(s for s in wins[0]['segments'] if s['source_id']==sid)
 e={k:s[k] for k in ['source_id','text','start_char','end_char']}; e['quote']=e.pop('text');e['role']='basis'
 raw['candidates'].append(dict(candidate_id=f'C{i:03}',statement=statement,actor='Stakeholder',modality='日常用途或期望；不推定强制要求',context=[],origin=origin,pass_id='P1',window_ids=[a['window_id'] for a in wins],evidence_candidates=[e]))
write(P/'work/raw-candidates.json',raw)
