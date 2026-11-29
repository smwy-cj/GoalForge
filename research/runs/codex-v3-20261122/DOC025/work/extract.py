exec(open('research/runs/codex-v3-20261122/DOC025/work/build.py',encoding='utf-8').read().split('for i,(turn,statement,origin)')[0])
raw=read(P/'work/raw-candidates.json');d=read(P/'prepared/source-input.json');d['schema_version']='goalforge-extraction-3';d['status']='completed';d['candidates']=[];d['review_questions']=[];d['limitations']=['仅所提供访谈；现有用途不等于全体用户需求。使用时长文本存在编码/转写异常，未据此设指标。']
contexts={1:['受访者的日常核心用途；实现效果不保证其他人回应。'],2:['受访者的日常核心用途。'],3:['日常浏览职位及收到的推荐；不限定软件工程师示例。'],5:['日期、经验级别为举例；筛选适用于受访者要查找的职位。'],6:['感兴趣的职位；提交前检查资料，按提示可能需补充简历或回答特定问题。'],7:['频繁使用的信息流，包括人脉、关注公司、平台推荐及加入群组的帖子。'],8:['感兴趣的帖子，如技术文章；点赞属于受访者实际使用。'],9:['感兴趣时有时评论；不要求每帖评论。'],10:['已经知道希望联系的人是谁时。'],11:['留言可选；不得保证连接请求被接受。'],12:['推荐依据为受访者描述的平台现状。'],13:['群组看起来活跃且与自己相关时。'],14:['已经加入群组。'],15:['与同一群组成员建立联系。'],16:['开启搜索提醒后；按设置经应用或邮件接收；关于推荐依据是受访者信念。'],17:['每项已保存筛选分别设置；每日或每周为原文可选频率。'],18:['按偏好选择通知类型；应用或邮件见通知用途。'],19:['维持访问已保存职位的流程。'],20:['在我的职位分类中查看；从功能介绍推断为有用的维持意图。'],21:['按需要编辑关于、教育、职位等栏目；保存使更改生效。'],22:['受访者在求职资料维护场景介绍的能力；维持意图为推断。'],23:['个人资料中的 open to 设置，标明正在寻找新工作并保留偏好。'],24:['愿望目标；现有过滤选项不足，不据此推断唯一技术实现。'],25:['受访者报告请求可能被忽略且将其归因于网络外限制和隐私设置；改善意图为推断，限制成因未独立验证，不推出绕过隐私。']}
for i,c in enumerate(raw['candidates'],1):
 if i==4: continue
 g={k:c[k] for k in ['statement','origin','actor','evidence_candidates']};g['candidate_id']=f'G{i:03}';g['context']=contexts[i];g['review_status']='pending';g['inference']=None if c['origin']=='explicit' else {'basis_candidate_ids':[],'reason':'受访者在常用流程或痛点中介绍此能力及作用，推断其维持/改善意图；不当成明确承诺。','assumptions':['该流程对受访者仍有使用价值。']}
 if i==7: g['evidence_candidates']+=raw['candidates'][3]['evidence_candidates'];g['context']+=['承接日常查看人脉动态用途。']
 if i==18: g['evidence_candidates']+=raw['candidates'][15]['evidence_candidates']
 d['candidates'].append(g)
write(P/'work/extraction.json',d)
