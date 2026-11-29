"""Explicit Codex judgments after source reading; not automatic semantic matching."""
from pathlib import Path
import json,re,hashlib
O=Path(__file__).resolve().parent
items=json.loads((O/'rq2-items.json').read_text(encoding='utf-8'))
# Each row: reference id, scores [old,run01,run02,run03], maps in same order,
# source turns, reference status, rationale. 2 full content,1 partial,0 absent.
D={
'DOC023':[
('G1','2222','G01|G001|G001|G001','3','supported','连接数量均有表达'),
('G2','2222','G02|G002|G001|G002','3','supported','允许目的与数量合并在同一节点'),
('G3','2222','G03|G003|G002|G003','3,11','supported','限定现任目标公司员工'),
('G4','2222','G04|G003|G002|G003','3','qualified','原文为增加被看到机会；新前两轮在条件内，第三轮在陈述内'),
('A1','1211','G05+G08+G09|G004+G005+G006+G007|G003+G004+G005+G006|G004+G006+G007','7','qualified','旧缺明确公司学校组合搜索；run02未保留不接受则pending；run03缺接受后的聊天且maybe变成确定请求。按钮位置不单独扣分'),
('A2','1222','G05+G06|G004+G005|G003+G004|G004+G005','9,11','supported','旧版有筛选条件，但缺明确双关键词查询动作'),
('A3','2122','G05+G07+G08|G005+G006|G004+G005|G005+G007','9,11','qualified','run01有校友身份但未表达提升帮助概率；run02条件筛选与请求有，概率目的未表达应计部分')],
'DOC031':[
('G1','2222','G01+G02|G001|G001|G001+G002','5,7','supported','校园限定与无需保存联系方式均表达'),
('G2','2222','G04+G06|G002+G004|G002+G004|G003+G005','9','supported','频道传播和了解动态共同承接'),
('G3','2222','G07|G005|G005|G006','11,13','supported','即时团队文件分享'),
('G4','2222','G08|G006|G010|G007','19','supported','关键词历史搜索；run02内容完整但自身支持标签为insufficient，另记支持判断问题'),
('G5','1111','G01+G09|G010|G008|G010','5,23,25,27','overstated','原文继续使用Slack且允许电话邮件；没有明确避免其他工具以减少中断的总体要求，各版本只承接前半'),
('A1','2222','G01|G001|G001|G001+G002','7,11','supported','即时个人联系可承接，不要求复制每个界面名称'),
('A2','2222','G05|G003|G003|G004','9','supported','加入频道可看历史'),
('A3','2222','G07|G005|G005|G006','17','background','核心选择对象附加文件发送均承接；左侧列表位置为演示细节不要求成为规范目标'),
('A4','2222','G08|G006|G010|G007','19','background','关键词搜索过去资料；具体课程名称和顶部位置视为实例')],
'DOC010':[
('G1','2222','G01+G03|G003|G002+G003|G003','7,17,19','supported','按天气规划旅行'),
('G2','2222','G04|G003+G004|G006|G003+G006','17,33','supported','目的地或当地天气'),
('G3','2222','G03|G003|G003|G003','19','qualified','每周预报限定旅行场景'),
('G4','1111','G03|G003+G012|G002+G003|G002+G014','19,25','overstated','原文日常查日预报，旅行前查周预报；未明确旅行每天均先查再活动'),
('G5','2222','G05+G08|G006+G008|G008+G011+G012|G008+G011','39,49,63','supported','及时极端天气消息'),
('G6','2222','G05+G08|G006+G008|G008+G011|G008+G010','39,49','qualified','突变更新的支持主要在极端天气和降雨条件'),
('G7','2222','G02|G001|G001|G001','7,37','supported','日常穿戴准备'),
('G8','2202','G02+G13|G001||G004','13','background','起床查询在旧版及run01条件中；run02没有早晨查询，只设置早晨通知'),
('G9','2002','G13|||G004','13','background','语音助手路径在run01/02遗漏'),
('G10','2002','G13|||G004','13','background','助手无效时转应用'),
('G11','2222','G09|G009|G012|G011','51,69','supported','实时天气'),
('G12','1111','G07|G007|G009|G009','41,65','background','各版有日间通知，未明确主动查看设备动作；参考为操作描述'),
('G13','2222','G01+G06|G001+G002+G005|G001+G002+G007|G001+G002+G007','7,35','supported','依天气决定活动'),
('G14','1001','G13|||G004','13','unsupported_part','assistant有原文，widgets未在本次原文中找到；不把未生成widgets当可靠遗漏'),
('G15','2002','G13|||G004','13','duplicate','与G8/G9重复，无独立额外意图'),
('G16','2222','G01|G001+G002|G001+G002|G001+G002','7,13','duplicate','与G13及日常准备大幅重复'),
('A1','2222','G02+G03|G001+G012|G001+G005|G001+G014','19,25','background','日常查天气'),
('A2','2002','G13|||G004','13','background','开应用查详情，其他轮仅说接收信息不足以对应该路径'),
('A3','2222','G05+G06|G005+G006|G007+G008|G007+G008','35,39','supported','极端天气信息及应对'),
('A4','2222','G02|G001|G001|G001','7,37','supported','按天气穿戴'),
('A5','2222','G01+G03|G002+G003|G002+G003|G002+G003','7,17','supported','旅行活动规划'),
('A6','2222','G07|G007|G009|G009','41','supported','常规通知频次'),
('A7','2221','G07+G08+G09|G007+G008|G009+G011+G012|G009+G010+G011','49,63,65','qualified','run03未明确常规通知与恶劣天气的例外关系；其他轮跨目标条件共同承接'),
('A8','2002','G13|||G004','13','background','与G9重复的语音查询路径'),
('A9','2122','G02|G001|G005|G005','25','background','run01只保留早晨而未每次出门前检查'),
('A10','2222','G04|G003+G004|G006|G003+G006','17,33','background','特定地方天气'),
('A11','1111','G02|G001+G012|G001|G001+G014','19,37','unsupported_part','日常预报有依据，逐日观察温度波动未明确表达'),
('A12','1111','G06|G005|G007|G007','35','overstated','原文推迟活动，立即响应的时限没有明确支持'),
('A13','1111','G01+G03|G002+G003|G002+G003|G002+G003','17,25','unsupported_part','计划活动时查询有依据，计划变更后再次检查未明确要求')]
}
# Correct A3 based on source-sensitive reading: run02 lacks alumni-purpose clause.
D['DOC023'][-1]=tuple(['A3','2112',*D['DOC023'][-1][2:]])
out=[]
for doc,rows in D.items():
 refs={i['id']:i for i in items if i['document']==doc and i['kind']!='paper_machine'}
 assert set(refs)=={r[0] for r in rows}
 for iid,sc,mp,ts,status,reason in rows:
  maps=mp.split('|');assert len(maps)==len(sc)==4
  out.append({'document':doc,'reference_id':iid,'reference_text':refs[iid]['text'],'reference_kind':refs[iid]['kind'],'source_turns':[doc+':T'+t.zfill(3) for t in ts.split(',')],'reference_status':status,'scores':dict(zip(['old','run01','run02','run03'],map(int,sc))),'goal_maps':dict(zip(['old','run01','run02','run03'],maps)),'rationale':reason,'reviewer':'Codex posterior nonblind','review_date':'2026-11-10'})
(O/'formal-batch1-judgments.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
print('Saved',len(out),'reference judgments,',len(out)*4,'version comparisons')
