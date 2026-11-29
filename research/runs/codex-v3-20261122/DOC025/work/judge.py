from pathlib import Path
import json
P=Path('research/runs/codex-v3-20261122/DOC025')
def read(p):return json.loads(p.read_text(encoding='utf-8'))
def write(p,d):
 with p.open('x',encoding='utf-8',newline='\n') as f:json.dump(d,f,ensure_ascii=False,indent=2);f.write('\n')
d=read(P/'work/extraction.json');j=read(P/'work/judgments-template.json')
reasons={1:'明确说明使用平台扩展职业网络，属于日常用途。',2:'明确说明使用平台保持了解行业动态。',3:'明确说明打开应用浏览职位发布和收到的职位推荐。',5:'详细说明关键词、地点和筛选查找流程；日期与经验是例子。',6:'明确赞赏Easy Apply节省时间，自动使用资料，仍可能补件并复核后提交。',7:'最常使用信息流，描述其来源；同时承接日常人脉动态浏览，没有强制所有来源同时出现。',8:'明确报告感兴趣时点赞。',9:'明确报告有时评论，保留可选频率。',10:'在已知姓名时搜索并进入对应资料。',11:'明确描述可选留言的请求发送；未把接受请求作为保证。',12:'明确描述按个人资料与连接推荐群组并浏览。',13:'明确说明看到活跃相关群组会加入。',14:'说明入组后可看帖子，结合此前常用群组信息流保留用途。',15:'明确在群组成员中连接他人的用途。',16:'明确说明开启搜索提醒后经应用或邮件收到职位列表，关于算法的信念不升级成事实。',17:'明确可按各保存过滤器选择每日或每周频率。',18:'明确可设置通知类型，应用或邮件的选择在相邻说明中有依据。',19:'明确介绍访问已保存职位列表的流程。',20:'从保存职位管理场景中介绍其他状态分类，推断维持按状态查看的用途。',21:'本人已有多次编辑，描述编辑栏目并保存使变化生效。',22:'个人求职资料维护中介绍上传简历能力，推断其维持价值，未声称已实际上传或必须上传。',23:'明确介绍个人资料open to设置及求职偏好；偏好是同一状态配置的限定。',24:'明确希望增加按技能技术筛选，软件/编程语言为所需内容，未限制具体技术。',25:'把网络外连接受阻称为挑战，正面支持改善连接受阻的推断；不声称应绕过隐私或强制他人回应。'}
for g in d['candidates']:
 n=int(g['candidate_id'][1:]);a=j['judgments'][g['candidate_id']];a.update(label='inferred' if g['origin']=='inferred' else 'direct',rationale=reasons[n],supported_parts=[g['statement']],unsupported_parts=[],assumptions=[] if g['origin']=='explicit' else g['inference']['assumptions'],reasoning_steps=['核对问题、回答与全篇条件；'+reasons[n]])
write(P/'work/judgments.json',j)
