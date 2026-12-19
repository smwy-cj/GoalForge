'use strict';

const $ = id => document.getElementById(id);
const payload = JSON.parse($('payload').textContent);
const {model, binding: bound} = payload;
const relationTypes = {specialization:'范围具体化', operationalization:'实现方式', contribution:'有助于', precedes:'过程先后'};
const relationStates = {supported:'有依据的联系', proposed:'待确认联系', rejected:'已否定联系'};
const supportLabels = {direct:'原文直接支持', inferred:'根据原文推断', insufficient:'依据待补充'};
const kindNames = {goal:'目标', relation:'联系', group:'层级', model:'整体'};
const decisions = {accept:'可以', modify:'需要修改', defer:'暂不确定'};
const issueTargets = new Map();
function isActive(group) {
  return group.status === 'supported' && group.completeness === 'complete';
}

const evidence = new Map(model.evidence_index.map(item => [item.evidence_id, item]));
const records = [
  ...model.goals.map(data => ({kind:'goal', id:data.goal_id, data})),
  ...(model.relations || []).map(data => ({kind:'relation', id:data.relation_id, data})),
  ...model.refinement_groups.map(data => ({kind:'group', id:data.group_id, data})),
  {kind:'model', id:model.model_id, data:model}
];
const recordKey = ({kind,id}) => kind + ':' + id;
const recordsByKey = new Map(records.map(record => [recordKey(record), record]));
const overall = records.at(-1);
const modelRecords = records.slice(0, -1);
const activeGroups = model.refinement_groups.filter(isActive);
const refinements = model.refinement_groups;
const inFrame = new Set(refinements.flatMap(group => [group.parent_id, ...group.child_ids]));
const groupsByParent = new Map();
for (const group of activeGroups) {
  if (!groupsByParent.has(group.parent_id)) groupsByParent.set(group.parent_id, []);
  groupsByParent.get(group.parent_id).push(group.group_id);
}
const hasAlternatives = [...groupsByParent.values()].some(ids => ids.length > 1);
const goals = new Map(model.goals.map(goal => [goal.goal_id, goal]));
const goalDisplay = new Map(Object.entries(payload.display || {}));
const goalTitle = id => goalDisplay.get(id)?.title || goals.get(id).statement;
const counts = {goal: model.goals.length, relation:(model.relations || []).length, group:model.refinement_groups.length};
const supportedLinks = (model.relations || []).filter(r => r.status === 'supported');
const mappedGoals = new Set(supportedLinks.flatMap(r => [r.source_id,r.target_id]));
const modelTitle = model.scope.document_id + ' 目标模型';

for (const issue of [...model.issues].sort((a,b) => Number(Boolean(b.blocking)) - Number(Boolean(a.blocking)))) {
  const key = issue.target_type + ':' + issue.target_id;
  if (!issueTargets.has(key)) issueTargets.set(key, []);
  const issues = issueTargets.get(key);
  if (!issues.some(item => item.message === issue.message)) issues.push(issue);
}
const issuesFor = record => issueTargets.get(recordKey(record)) || [];
const questions = [...issueTargets.keys()].map(key => recordsByKey.get(key));
const localConfig = JSON.parse($('local-save-config')?.textContent || 'null');
const storageScope = bound.sha256 + (localConfig?.storage ? ':'+localConfig.storage : '');
const key = 'goalforge-simple-feedback:' + storageScope;
const locationKey = 'goalforge-review-location:' + storageScope;
const mobile = matchMedia('(max-width: 880px)');
const views = [
  ['graph',counts.group ? '模型框架' : '目标图'],
  ...(payload.relations_svg ? [['links','联系图']] : []),
  ['goal','目标',counts.goal],
  ['group','精化',counts.group],
  ...(model.relations ? [['relation','联系',counts.relation]] : []),
  ['issues','待确认',questions.length]
];
let feedback = SimpleReview.empty(bound, model), storageProblem = '';
let selected = null, visibleRecords = [], pendingImport = null, exportSnapshot = null, busy = false;
let view = 'goal', query = '', kindFilter = '', statusFilter = '', typeFilter = '', unrecorded = false;
let dagScale = 1, diagramView = '', graphNodes = new Map(), graphEdges = [];
let outsideOnly = false;
let showNetwork = supportedLinks.length > 0 && !mobile.matches;
const isDiagram = id => id === 'graph' || id === 'links';
const showingDiagram = () => isDiagram(view) && !query;

try {
  const raw = localStorage.getItem(key);
  if (raw) {
    const data = JSON.parse(raw);
    const errors = SimpleReview.validate(data, model, bound);
    if (errors.length) storageProblem = '旧草稿未恢复。' + errors.join(' ');
    else feedback = data;
  }
} catch {
  storageProblem = '无法读取浏览器草稿，请及时导出或复制意见。';
}

function add(parent, tag, text, className) {
  const element = document.createElement(tag);
  if (text !== undefined) element.textContent = text;
  if (className) element.className = className;
  parent.append(element);
  return element;
}

function button(parent, text, handler, className) {
  const element = add(parent, 'button', text, className);
  element.type = 'button';
  element.onclick = handler;
  return element;
}

function entry(kind, id) {
  return feedback.entries.find(item => item.target_type === kind && item.target_id === id);
}

function hasOpinion(record) {
  return Boolean(entry(record.kind, record.id));
}

function persist() {
  feedback.status = 'draft';
  try {
    localStorage.setItem(key, JSON.stringify(feedback));
    storageProblem = '';
  } catch {
    storageProblem = '浏览器草稿未保存，请导出或复制。';
  }
  updateProgress();
}

function updateProgress() {
  const summary = SimpleReview.summary(feedback, model);
  const done = summary.goals + summary.groups + summary.relations;
  $('progress').textContent = `已记录 ${done} / ${modelRecords.length} 项`;
  $('saveStatus').textContent = storageProblem || (localConfig?.latest && localConfig.latest !== model.version ?
    '历史版本 · 请在最新版提交审核' :
    (summary.drafts ? `有 ${summary.drafts} 项意见尚未记录，可导出草稿。` :
      localConfig?.review ? '浏览器草稿 · 提交后自动归档' : '离线预览 · 本地提交请用 start-review.cmd'));
  document.body.classList.toggle('save-warning',Boolean(storageProblem));
  $('reviewFirst').disabled = !visibleRecords.some(record => !hasOpinion(record));
}

function nameOf({kind,data}) {
  if (kind === 'goal') return goalTitle(data.goal_id);
  if (kind === 'model') return '整体与遗漏意见';
  if (kind === 'group') return goalTitle(data.parent_id);
  return goalTitle(data.source_id) + ' → ' + goalTitle(data.target_id);
}

function stateOf({kind,data}) {
  if (kind === 'goal') return supportLabels[data.support.label] || '依据待核对';
  if (kind === 'group') return data.kind.toUpperCase() + (isActive(data) ? ' · 成立层级' : ' · 候选层级 · 待确认');
  if (kind === 'relation') return relationStates[data.status];
  return '整体';
}

function stateColor({kind,data}) {
  if (kind === 'relation' && data.status === 'rejected') return ' rejected';
  if ((kind === 'goal' && data.support.label !== 'direct') || data.status === 'proposed' ||
      (kind === 'group' && !isActive(data))) return ' pending';
  return '';
}

function refsFor(record) {
  return (record.data.evidence_ids || []).map(id => evidence.get(id)).filter(Boolean);
}

const searchable = new Map(records.map(record => {
  const d = record.data;
  const endpoints = record.kind === 'relation' ? [d.source_id,d.target_id] :
    record.kind === 'group' ? [d.parent_id,...d.child_ids] : record.kind === 'goal' ? [record.id] : [];
  const text = [record.id, nameOf(record), stateOf(record), relationTypes[d.type], d.actor, d.rationale,
    ...endpoints.flatMap(id => [goals.get(id).statement,...Object.values(goalDisplay.get(id) || {})]),
    d.source_id, d.target_id, d.parent_id, ...(d.child_ids || []),
    ...(d.conditions || []), ...(d.assumptions || []), d.inference?.reason,
    ...(d.checks || []).flatMap(check => [check.scenario, check.rationale]),
    ...issuesFor(record).map(issue => issue.message),
    ...refsFor(record).flatMap(item => [item.evidence_id, item.source_id, item.quote])
  ].filter(Boolean).join('\n').toLocaleLowerCase();
  return [record, text];
}));

function getResults() {
  let list;
  if (query) {
    list = records.filter(record => searchable.get(record).includes(query));
    const exact = list.find(record => record.id.toLocaleLowerCase() === query);
    if (exact) list = [exact, ...list.filter(record => record !== exact)];
  } else if (view === 'issues') {
    list = questions;
  } else if (isDiagram(view)) {
    drawGraph();
    list = [...graphNodes.keys()].map(key => recordsByKey.get(key));
  } else {
    list = modelRecords.filter(record => record.kind === view);
  }
  return list.filter(record => (!outsideOnly || !inFrame.has(record.id)) && (!kindFilter || kindFilter === record.kind) &&
    (!statusFilter || [record.data.status, record.data.support?.label].includes(statusFilter)) &&
    (!typeFilter || record.data.type === typeFilter) && (!unrecorded || !hasOpinion(record)));
}

function filterControl(parent, title, pairs, current, changed) {
  const label = add(parent, 'label', title);
  const select = add(label, 'select');
  for (const [value, text] of pairs) add(select, 'option', text).value = value;
  select.value = current;
  select.onchange = () => changed(select.value);
}

function drawControls() {
  $('views').replaceChildren();
  for (const [id,label,count] of views) {
    const tab = button($('views'), label, () => changeView(id, true, isDiagram(id) ? selected : null));
    tab.dataset.view = id;
    tab.setAttribute('aria-pressed', String(id === view && !query));
    if (isDiagram(id)) tab.className = 'diagramTab';
    else add(tab, 'small', count);
  }
  const filters = $('filters');
  filters.replaceChildren();
  filters.hidden = showingDiagram();
  if (filters.hidden) return;
  if (query || view === 'issues') {
    filterControl(filters, '对象', [['','全部'], ...Object.entries(kindNames)], kindFilter, value => {
      kindFilter = value; refreshResults();
    });
  }
  if (!query && view === 'goal') {
    filterControl(filters, '依据', [['','全部'], ...Object.entries(supportLabels)], statusFilter, value => {
      statusFilter = value; refreshResults();
    });
    if (inFrame.size && inFrame.size < counts.goal) {
      const label = add(filters,'label');
      const check = add(label,'input');
      check.type = 'checkbox';
      check.checked = outsideOnly;
      check.onchange = () => { outsideOnly = check.checked; refreshResults({resetScroll:true}); };
      label.append('未参与精化');
    }
  }
  if (!query && view === 'group') {
    const label = add(filters, 'label', '状态');
    const select = add(label, 'select');
    for (const [value,text] of [['','全部'],['active','成立层级'],['candidate','候选层级']]) {
      add(select,'option',text).value = value;
    }
    select.value = groupFilter;
    select.onchange = () => { groupFilter = select.value; refreshResults(); };
  }
  if (!query && view === 'relation') {
    filterControl(filters, '状态', [['','全部'], ...Object.entries(relationStates)], statusFilter, value => {
      statusFilter = value; refreshResults();
    });
    filterControl(filters, '类型', [['','全部'], ...Object.entries(relationTypes)], typeFilter, value => {
      typeFilter = value; refreshResults();
    });
  }
  const label = add(filters, 'label');
  const check = add(label, 'input');
  check.type = 'checkbox';
  check.checked = unrecorded;
  check.onchange = () => { unrecorded = check.checked; refreshResults(); };
  label.append('仅未记录');
}

function drawRows() {
  const parent = $('rows');
  parent.replaceChildren();
  const graph = showingDiagram();
  document.body.classList.toggle('on-map',graph);
  $('graph').hidden = !graph;
  parent.hidden = graph;
  if (graph) {
    drawGraph();
    highlightGraph();
    return;
  }
  setWide(false);
  for (const record of visibleRecords) {
    const row = button(parent, undefined, () => openRecord(record, {reveal:true}), 'row');
    row.dataset.record = recordKey(record);
    row.setAttribute('aria-current', String(selected === record));
    const meta = add(row, 'span', undefined, 'rowMeta');
    add(meta, 'span', record.id, 'code');
    add(meta, 'span', stateOf(record), 'flag' + stateColor(record));
    if (record.kind === 'goal' && goalDisplay.get(record.id)?.category)
      add(meta,'span',goalDisplay.get(record.id).category+'型','flag neutral');
    const draft = feedback.form_drafts[recordKey(record)];
    const recorded = entry(record.kind,record.id);
    if (draft || recorded) add(meta,'span',draft ? '有草稿' : '已记录 · '+decisions[recorded.decision]);
    const issues = issuesFor(record);
    const isChecklist = !query && view === 'issues' && issues.length;
    add(row, 'span', isChecklist ? issues[0].message : nameOf(record), 'rowTitle');
    if (isChecklist) add(row, 'span', nameOf(record), 'rowDescription');
    if (record.kind === 'relation') {
      add(meta,'span',relationTypes[record.data.type]);
    }
  }
  if (!visibleRecords.length) {
    const message = query ? '没有匹配的记录。' : unrecorded ? '当前范围没有未记录的项目。'
      : !model.goals.length ? '本次资料未提取到目标。' : '当前视图没有相关记录。';
    const empty = add(parent, 'div', message, 'empty');
    if (query || kindFilter || statusFilter || typeFilter || groupFilter || unrecorded) {
      button(empty,'重置筛选', () => changeView(view), 'quiet');
    }
  }
}

let groupFilter = '';
function refreshResults({resetScroll=false} = {}) {
  if (resetScroll) $('browseBody').scrollTop = 0;
  visibleRecords = getResults();
  if (view === 'group' && groupFilter && !query) {
    visibleRecords = visibleRecords.filter(record => isActive(record.data) === (groupFilter === 'active'));
  }
  if (!visibleRecords.includes(selected)) selected = visibleRecords[0] || (!query && !modelRecords.length ? overall : null);
  drawRows();
  drawDetail();
  updateProgress();
}

function changeView(next, focus=false, preferred=null, outside=false) {
  if (next === 'links' && preferred?.kind === 'relation' && preferred.data.status !== 'supported')
    showNetwork = false;
  view = next;
  outsideOnly = outside;
  document.body.classList.remove('reading','focus-mode');
  setFocusButton(false);
  query = kindFilter = statusFilter = typeFilter = groupFilter = '';
  unrecorded = false;
  $('search').value = '';
  selected = preferred;
  setWide(isDiagram(next) && !mobile.matches);
  drawControls();
  refreshResults({resetScroll:true});
  if (isDiagram(view)) fitGraph(true);
  if (focus) {
    if (isDiagram(next)) history.replaceState({view},'',location.href.split('#')[0]);
    else if (selected) remember(selected);
    $('views').querySelector('[data-view="'+next+'"]').focus();
  }
  if (preferred) bringSelectionIntoView();
}

function remember(record) {
  const hash = encodeURIComponent(record.id);
  history.replaceState({record:recordKey(record),view,showNetwork}, '', '#' + hash);
  offerResume(record);
  try { localStorage.setItem(locationKey, recordKey(record)); } catch { /* Optional reading position. */ }
}

function bringSelectionIntoView() {
  const current = $('rows').querySelector('[aria-current="true"]');
  if (!current || current.offsetWidth === 0) return current;
  const pane = $('browseBody'), row = current.getBoundingClientRect(), box = pane.getBoundingClientRect();
  if (row.top < box.top) pane.scrollTop -= box.top - row.top;
  else if (row.bottom > box.bottom) pane.scrollTop += row.bottom - box.bottom;
  return current;
}

function openRecord(record, {reveal=false, jump=false} = {}) {
  if (!record) return;
  if (jump) {
    const targetView = record.kind === 'model' ? (questions.includes(record) ? 'issues' : view) : record.kind;
    changeView(targetView, false, record);
  }
  const wasWide = document.body.classList.contains('diagram-wide');
  selected = record;
  if (reveal) {
    document.body.classList.remove('focus-mode');
    setFocusButton(false);
    setWide(false);
    document.body.classList.add('reading');
  }
  remember(record);
  drawRows();
  drawDetail();
  bringSelectionIntoView();
  if (showingDiagram() && !mobile.matches) {
    if (wasWide) fitGraph();
    focusGraph();
  }
  if (reveal) $('detail').querySelector('h2')?.focus({preventScroll:true});
}

function goBack() {
  document.body.classList.remove('reading');
  if (showingDiagram() && selected) {
    setWide(!mobile.matches);
    drawGraph();
    if (!mobile.matches || !canvas.querySelector('svg')?.style.width) fitGraph(true);
    canvas.focus({preventScroll:true});
    highlightGraph();
    history.replaceState({view},'',location.href.split('#')[0]);
  }
  else (bringSelectionIntoView() || $('search')).focus({preventScroll:true});
}

function nextUnrecorded() {
  const index = visibleRecords.indexOf(selected);
  return [...visibleRecords.slice(index + 1), ...visibleRecords.slice(0, index + 1)]
    .find(record => !hasOpinion(record));
}

function recordLink(parent, record, prefix='') {
  button(parent, prefix + record.id + '　' + nameOf(record), () => {
    if ($('infoDialog').open) $('infoDialog').close();
    if ($('cycleDialog').open) $('cycleDialog').close();
    openRecord(record, {jump:true, reveal:true});
  }, 'linkRecord');
}

function fold(parent, title) {
  const section = add(parent,'details',undefined,'fold');
  add(section,'summary',title);
  return section;
}

function listText(parent, values) {
  const list = add(parent,'ul');
  for (const value of values) add(list,'li',value);
}

const locatorNames = {paragraph:'段落',page:'页码',slide:'幻灯片',turn:'轮次',line_start:'起始行',line_end:'结束行'};
function appendQuote(parent, item) {
  const box = add(parent,'blockquote');
  add(box,'p',item.quote);
  const loc = Object.entries(item.original_locator || {})
    .filter(([key]) => !['start_char','end_char'].includes(key))
    .map(([key,value]) => (locatorNames[key] || key) + ' ' + value);
  add(box,'small',[...loc,item.source_id,item.evidence_id].join(' · '));
  if (!['native_text','human_verified'].includes(item.recognition_status)) {
    add(box,'small','依据来自识别稿，请对照原件。');
  }
}

function evidenceBlock(parent, refs) {
  if (!refs.length) return;
  const section = add(parent,'section');
  const header = add(section,'div',undefined,'evidenceHead');
  add(header,'h3','原文依据');
  add(header,'span',undefined,'fill');
  const quoteBox = add(section,'div');
  quoteBox.setAttribute('aria-live','polite');
  let index = query ? Math.max(0,refs.findIndex(item =>
    [item.quote,item.evidence_id,item.source_id].join(' ').toLocaleLowerCase().includes(query))) : 0;
  const counter = add(header,'span',undefined,'counter');
  const prev = button(header,'‹',() => { index--; renderQuote(); });
  const next = button(header,'›',() => { index++; renderQuote(); });
  prev.setAttribute('aria-label','上一段原文');
  next.setAttribute('aria-label','下一段原文');
  prev.hidden = next.hidden = refs.length === 1;
  function renderQuote() {
    counter.textContent = (index + 1) + ' / ' + refs.length;
    quoteBox.replaceChildren();
    appendQuote(quoteBox, refs[index]);
    if (index === 0 && document.activeElement === prev) next.focus();
    if (index === refs.length - 1 && document.activeElement === next) prev.focus();
    prev.disabled = index === 0;
    next.disabled = index === refs.length - 1;
  }
  renderQuote();
}

function relatedRecords(record) {
  return modelRecords.filter(item => {
    if (item.kind === 'relation') return [item.data.source_id,item.data.target_id].includes(record.id);
    if (item.kind === 'group') return [item.data.parent_id,...item.data.child_ids].includes(record.id);
    return false;
  });
}

function drawGoalDescription(parent, goal, printing) {
  const view = goalDisplay.get(goal.goal_id);
  if (!view) return;
  if (view.category) {
    const inferred = goal.origin === 'inferred';
    const card = add(parent,'div',undefined,'goalDescription'+(inferred ? ' inferred' : ''));
    const top = add(card,'div',undefined,'goalCaption');
    add(top,'strong',view.label+(inferred ? ' · 推断' : ''));
    add(top,'span',view.category+'型');
    add(card,'p',view.description);
  }
  const facts = printing ? parent : fold(parent,'需求要素与模型原句');
  const table = add(facts,'dl',undefined,'goalFacts');
  for (const [name,value] of [
    ['需求主体',view.role],['适用场景',view.scene],['期望结果',view.result],['预期价值',view.value],
    ['达成标准',view.criterion],['模型原句',goal.statement],['模型主体',goal.actor],
    ['目标来源',goal.origin === 'explicit' ? '原文明确表达' : '根据原文推断']
  ]) {
    if (!value || (name === '模型主体' && value === view.role)) continue;
    add(table,'dt',name);
    add(table,'dd',value);
  }
  if (!printing && query && [goal.statement,view.criterion,view.role,view.scene].some(
      value => value?.toLocaleLowerCase().includes(query))) facts.open = true;
}

function drawRecord(parent, record, printing=false) {
  const {kind,data,id} = record;
  const title = kind === 'relation' ? relationTypes[data.type] + ' · ' + stateOf(record)
    : kind === 'group' && printing ? stateOf(record) + ' · ' + nameOf(record) : nameOf(record);
  const heading = add(parent, printing ? 'h3' : 'h2', printing ? id + '　' + title : title);
  heading.tabIndex = -1;
  if (printing && kind === 'goal') add(parent,'p',stateOf(record));
  if (kind === 'goal') drawGoalDescription(parent,data,printing);
  const issues = issuesFor(record);
  if (issues.length) {
    const callout = add(parent,'div',undefined,'notice');
    add(callout,'strong',issues.some(issue => issue.blocking) ? '影响审核' : '待确认');
    listText(callout, issues.map(issue => issue.message));
  }
  const extra = (label, values) => {
    if (!values.length) return;
    listText(printing ? parent : fold(parent,label), values);
  };
  const endpoint = (gid, label, container=parent) => {
    add(container,'strong',label);
    if (printing) add(container,'p',gid + '　' + goalTitle(gid));
    else recordLink(container, recordsByKey.get('goal:'+gid));
  };
  const parentId = kind === 'goal' ? id : kind === 'group' && isActive(data) ? data.parent_id : null;
  const alternatives = groupsByParent.get(parentId);
  if (alternatives?.length > 1) add(parent,'p',alternatives.join(' OR '),'code');
  if (kind === 'relation') {
    endpoint(data.source_id,'起点');
    endpoint(data.target_id,'终点');
    add(parent,'p',data.rationale);
  } else if (kind === 'group') {
    if (!printing && !(showingDiagram() && view === 'graph'))
      button(parent,'在框架图中定位',()=>locateInDiagram('graph',record),'quiet');
    endpoint(data.parent_id,'上层目标');
    add(parent,'strong','组内目标');
    for (const gid of data.child_ids) {
      if (printing) add(parent,'p',gid + '　' + goalTitle(gid));
      else recordLink(parent,recordsByKey.get('goal:'+gid));
    }
    add(parent,'p',data.rationale);
  } else if (kind === 'model') {
    add(parent,'p','可记录整体意见、资料缺漏或需要核查的建议。');
  }
  const refs = refsFor(record);
  if (printing) for (const ref of refs) appendQuote(parent,ref);
  else evidenceBlock(parent,refs);
  extra('适用条件',data.conditions || []);
  extra('分析假设',data.assumptions || []);
  if (kind === 'goal') {
    if (!printing && inFrame.has(id) && !(showingDiagram() && view === 'graph'))
      button(parent,'在框架图中定位',()=>locateInDiagram('graph',record),'quiet');
    if (!printing && mappedGoals.has(id) && !(showingDiagram() && diagramView === 'network'))
      button(parent,'在联系图中定位',()=>locateInDiagram('links',record),'quiet');
    if (!goalDisplay.has(id)) extra('目标主体',data.actor ? [data.actor] : []);
    extra('判断依据',[data.support.rationale, data.inference?.reason, ...(data.inference?.assumptions || [])].filter(Boolean));
    if (!printing) {
      const related = relatedRecords(record);
      if (related.length) {
        const section = fold(parent,'相关联系与层级 · '+related.length);
        for (const item of related) recordLink(section,item,stateOf(item)+' · ');
      }
    }
  }
  if (kind === 'group' && data.checks?.length) {
    const section = printing ? parent : fold(parent,'正常与异常场景');
    for (const check of data.checks) {
      const caseType = check.kind === 'normal' ? '正常场景' : '异常场景';
      const origin = check.origin === 'source' ? '来自原文' : '分析假设';
      const result = {supports:'在所述情形下支持',counterexample:'存在反例',unknown:'尚未确定'}[check.outcome];
      add(section,'strong',[caseType,origin,result].join(' · '));
      add(section,'p',check.scenario);
      add(section,'p',check.rationale);
      for (const ref of check.evidence_ids || []) appendQuote(section,evidence.get(ref));
    }
  }
  if (!printing && kind === 'group' && data.relation_ids?.length) {
    const section = fold(parent,'相关联系');
    for (const rid of data.relation_ids) recordLink(section,recordsByKey.get('relation:'+rid));
  }
}

function drawDetail() {
  const bar = $('readerBar'), panel = $('detail');
  bar.replaceChildren();
  panel.replaceChildren();
  $('editor').replaceChildren();
  panel.scrollTop = 0;
  button(bar,showingDiagram() ? '‹ 返回全图' : '‹ 返回列表',goBack,'quiet back');
  if (!selected) {
    add(panel,'h2','当前没有可查看的记录');
    button(panel,'填写整体意见',() => openRecord(overall,{reveal:true}),'quiet');
    return;
  }
  add(bar,'span',selected.id,'code');
  add(bar,'span',stateOf(selected),'flag'+stateColor(selected));
  const index = visibleRecords.indexOf(selected);
  if (index >= 0 && visibleRecords.length > 1) {
    const pager = add(bar,'div',undefined,'pager');
    const prev = button(pager,'‹', () => openRecord(visibleRecords[index-1],{reveal:true}),'quiet');
    prev.disabled = index === 0;
    prev.setAttribute('aria-label','上一项');
    add(pager,'span',(index+1)+' / '+visibleRecords.length,'counter');
    const next = button(pager,'›', () => openRecord(visibleRecords[index+1],{reveal:true}),'quiet');
    next.disabled = index === visibleRecords.length-1;
    next.setAttribute('aria-label','下一项');
  }
  drawRecord(panel,selected);
  drawEditor(selected);
}

function drawEditor(record) {
  const {kind,id} = record, draftKey = recordKey(record);
  const form = add($('editor'),'form');
  const field = add(form,'fieldset',undefined,'choices');
  add(field,'legend','你的判断');
  const original = feedback.form_drafts[draftKey] || entry(kind,id) || {decision:'',comment:''};
  for (const [value,text] of Object.entries(decisions)) {
    const label = add(field,'label');
    const input = add(label,'input');
    input.type = 'radio';
    input.name = 'decision';
    input.value = value;
    input.checked = original.decision === value;
    label.append(' '+text);
  }
  const label = add(form,'label','意见或原因（需要修改或暂不确定时必填）','comment');
  const comment = add(label,'textarea');
  comment.name = 'comment';
  comment.rows = 2;
  comment.value = original.comment;
  label.hidden = !original.comment && (!original.decision || original.decision === 'accept');
  const editActions = add(form,'div',undefined,'editorActions');
  const supplemental = button(editActions,'补充意见',() => {
    label.hidden = false;
    supplemental.hidden = true;
    comment.focus();
  },'quiet');
  supplemental.hidden = !label.hidden;
  const message = add(form,'p');
  message.setAttribute('role','status');
  const undo = button(editActions,'撤回本项意见',() => {
    feedback.entries = feedback.entries.filter(item => item.target_type !== kind || item.target_id !== id);
    delete feedback.form_drafts[draftKey];
    persist();
    refreshResults();
    $('detail').querySelector('h2')?.focus({preventScroll:true});
  },'quiet');
  undo.hidden = !entry(kind,id) && !feedback.form_drafts[draftKey];
  const reviewStatus = add(editActions,'span',undefined,'counter');
  function updateReviewStatus() {
    const recorded = entry(kind,id);
    reviewStatus.textContent = feedback.form_drafts[draftKey] ? '有未记录的草稿'
      : recorded ? '已记录 · '+decisions[recorded.decision] : '尚未记录';
  }
  updateReviewStatus();
  const save = add(editActions,'button','记录意见','primary');
  save.type = 'submit';

  function stage() {
    const decision = form.elements.decision.value;
    if (decision && decision !== 'accept') {
      label.hidden = false;
      supplemental.hidden = true;
    }
    feedback.form_drafts[draftKey] = {target_type:kind, target_id:id, decision, comment:comment.value};
    remember(record);
    undo.hidden = false;
    persist();
    drawRows();
    updateReviewStatus();
    message.textContent = '';
  }

  form.oninput = stage;
  form.onsubmit = event => {
    event.preventDefault();
    const decision = form.elements.decision.value;
    if (!decision || (decision !== 'accept' && !comment.value.trim())) {
      message.textContent = '请选择判断，并为需要修改或暂不确定的意见填写原因。';
      if (decision) comment.focus();
      else field.querySelector('input').focus();
      return;
    }
    feedback.entries = feedback.entries.filter(item => item.target_type !== kind || item.target_id !== id);
    feedback.entries.push({target_type:kind, target_id:id, decision, comment:comment.value});
    delete feedback.form_drafts[draftKey];
    const upcoming = nextUnrecorded();
    persist();
    refreshResults();
    if (upcoming) openRecord(upcoming,{reveal:true});
    else if (!unrecorded) openRecord(record,{reveal:true});
    else goBack();
    $('announcement').textContent = '已记录 '+id+' 的意见'+(upcoming ? '，已打开下一项。' : '。');
  };
  save.textContent = visibleRecords.some(item => item !== record && !hasOpinion(item)) ? '记录并继续 →' : '记录意见';
}

function showInfo(mode) {
  const panel = $('infoContent');
  panel.replaceChildren();
  $('infoHeading').textContent = {summary:'审阅小结',brief:'阅读简报',scope:'资料范围与检查'}[mode];
  if (mode === 'summary') {
    const label = add(panel,'label','整体意见（选填）');
    const note = add(label,'textarea');
    note.value = feedback.note;
    note.rows = 3;
    note.oninput = () => { feedback.note = note.value; persist(); };
    for (const kind of ['goal','relation','group','model']) {
      const list = records.filter(record => record.kind === kind && hasOpinion(record));
      if (kind === 'relation' && !model.relations) continue;
      add(panel,'h3',kindNames[kind]+' · '+list.length+' / '+(counts[kind] ?? 1));
      for (const item of list) {
        const opinion = entry(kind,item.id);
        recordLink(panel,item,decisions[opinion.decision]+' · ');
        if (opinion.comment) add(panel,'p',opinion.comment);
      }
    }
    const drafts = Object.keys(feedback.form_drafts);
    if (drafts.length) {
      add(panel,'h3','尚未记录的表单');
      for (const key of drafts) recordLink(panel,recordsByKey.get(key));
    }
  } else if (mode === 'brief') {
    add(panel,'h3',modelTitle);
    add(panel,'p',`${counts.goal} 项目标 · ${counts.relation} 条联系 · ${activeGroups.length} 组成立层级 · ${counts.group-activeGroups.length} 组候选层级`);
    if (questions.length) {
      add(panel,'h3','优先确认');
      for (const record of questions) {
        const issue = issuesFor(record)[0];
        recordLink(panel,record,issue.message+'　');
      }
    }
    button(panel,'导出完整 Markdown',() => {
      $('infoDialog').close();
      openExport('model','model-md');
    },'primary');
    button(panel,'打印模型',() => window.print(),'quiet');
  } else {
    add(panel,'h3',modelTitle + ' · ' + model.version);
    listText(panel,model.limitations.length ? model.limitations : ['以交付包中的资料为审核范围。']);
    add(panel,'p',payload.report.readiness === 'blocked' ? '部分依据仍需核对。' : '已核对模型结构与原文版本。');
    add(panel,'p','独立语义审查、形式证明和人工审核分别记录。');
  }
  $('infoDialog').showModal();
}

function options(list){$('exportType').replaceChildren();list.forEach(([v,t])=>{const o=add($('exportType'),'option',t);o.value=v;});}
function openExport(mode='feedback', preferred){
 const modelFiles = [
   ['model-json','模型 JSON'],
   ['model-md','目标模型简报 Markdown'],
   ['model-svg',counts.group ? '目标模型框架 SVG' : '目标总览 SVG'],
   ...(model.relations ? [['relations-svg','目标联系 SVG']] : [])
 ];
 options(mode === 'model' ? modelFiles : [
   ['feedback','正式审核意见 JSON'], ['draft','审核草稿 JSON'], ['feedback-md','可读意见摘要 Markdown']
 ]);
 $('exportType').value=preferred || (mode==='draft'?'draft':mode==='model'?'model-json':'feedback');$('exportHeading').textContent=mode==='model'?'导出模型文件':'导出审核意见';prepareExport();$('exportDialog').showModal();
}
function prepareExport(){
 const type=$('exportType').value,packet=SimpleReview.packet(feedback,type==='feedback');let text,mime='application/json',extension='json',errors=[];
 if(type==='feedback'||type==='draft'){errors=SimpleReview.validate(packet,model,bound,type==='feedback');text=JSON.stringify(packet,null,2)+'\n';}
 else if(type==='feedback-md'){text=SimpleReview.markdown(SimpleReview.packet(feedback,false),model,payload.display);mime='text/markdown';extension='md';}
 else if(type==='model-json')text=JSON.stringify(model,null,2)+'\n';
 else if(type==='model-md'){text=payload.markdown;mime='text/markdown';extension='md';}
 else{text=type==='relations-svg'?payload.relations_svg:payload.svg;mime='image/svg+xml';extension='svg';}
 const name=(type==='relations-svg'?'goal-relations':type.startsWith('model-')?'goal-model':type==='draft'?'review-feedback-draft':'review-feedback')+'-'+model.model_id.replace(/[^a-zA-Z0-9_-]/g,'_')+'-'+model.version.replace(/[^a-zA-Z0-9._-]/g,'_')+'-'+new Date().toISOString().replace(/[:.]/g,'-')+'.'+extension;
 exportSnapshot={text,mime,name,errors,kind:type};$('exportInfo').textContent=`${name} · ${new Blob([text]).size} 字节`;$('exportError').textContent=errors.join(' ');$('errorLinks').replaceChildren();
 if(errors.length)for(const draft of Object.values(feedback.form_drafts))button($('errorLinks'),'返回未完成意见',()=>{$('exportDialog').close();openRecord(recordsByKey.get(draft.target_type+":"+draft.target_id),{jump:true,reveal:true});});
 $('saveFile').disabled=$('copyFile').disabled=$('showContent').disabled=$('saveAs').disabled=!!errors.length;$('saveAs').hidden=typeof window.showSaveFilePicker!=='function';$('exportText').value=text;$('manualCopy').hidden=true;$('confirmSaved').hidden=true;$('exportStatus').textContent=errors.length?'可切换到“审核草稿 JSON”先保存进度。':'保存或复制后，请把审核意见交回助手。';
}
function showText(message){$('manualCopy').hidden=false;$('exportStatus').textContent=message;$('exportText').focus();$('exportText').select();}
$('saveFile').onclick=async()=>{
 if(busy||!exportSnapshot||exportSnapshot.errors.length)return;busy=true;$('saveFile').disabled=true;const snapshot=exportSnapshot;
 try{const configNode=$('local-save-config');if(configNode){const config=JSON.parse(configNode.textContent);const response=await fetch(config.endpoint,{method:'POST',headers:{'Content-Type':'application/json','X-GoalForge-Token':config.token},body:JSON.stringify({kind:snapshot.kind,content:snapshot.text}),credentials:'omit'});const receipt=await response.json();if(!response.ok)throw new Error(receipt.error||'本地保存失败');$('exportStatus').textContent='文件已实际保存：'+receipt.path+'（'+receipt.bytes+' 字节）。请将审核意见交回助手。';}
 else{const url=URL.createObjectURL(new Blob([snapshot.text],{type:snapshot.mime+';charset=utf-8'})),a=document.createElement('a');a.href=url;a.download=snapshot.name;document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),60000);$('exportStatus').textContent='已发起浏览器下载，请检查下载列表；未收到文件时可复制或查看文本。';$('confirmSaved').hidden=false;}}
 catch(e){showText(e.name==='AbortError'?'保存已取消，内容仍保留。你也可以复制或手动保存。':'保存未完成：'+e.message+'。请复制或手动保存完整内容。');}
 finally{busy=false;$('saveFile').disabled=false;}
};
$('saveAs').onclick=async()=>{if(busy||!exportSnapshot||exportSnapshot.errors.length)return;busy=true;$('saveAs').disabled=true;try{const handle=await window.showSaveFilePicker({suggestedName:exportSnapshot.name});const writable=await handle.createWritable();await writable.write(exportSnapshot.text);await writable.close();$('exportStatus').textContent='文件已写入所选位置。审核意见仍需交回助手。';}catch(e){showText(e.name==='AbortError'?'保存已取消，内容仍保留，可复制或手动保存。':'无法写入所选位置：'+e.message+'。请复制或手动保存。');}finally{busy=false;$('saveAs').disabled=false;}};
$('copyFile').onclick=async()=>{if(!exportSnapshot||exportSnapshot.errors.length)return;try{await navigator.clipboard.writeText(exportSnapshot.text);$('exportStatus').textContent='完整内容已复制，可直接粘贴给助手；这不代表模型已经修改。';}catch(e){showText('无法自动复制，请在下方全选并复制完整内容。');}};
$('showContent').onclick=()=>showText('下方是完整导出内容，可全选复制，或另存为 UTF-8 文件。');
$('confirmSaved').onclick=()=>{$('exportStatus').textContent='已记录你确认文件保存。请将审核意见交回助手。';$('confirmSaved').hidden=true;};
$('exportType').onchange=prepareExport;$('closeExport').onclick=()=>$('exportDialog').close();$('exportFeedback').onclick=()=>openExport();$('exportDraft').onclick=()=>openExport('draft');$('modelFiles').onclick=()=>openExport('model');
function setWide(wide) {
  document.body.classList.toggle('diagram-wide',wide);
  $('wideGraph').textContent = wide ? '并排审核' : '返回全图';
  $('wideGraph').setAttribute('aria-pressed',String(wide));
}

function locateInDiagram(next,record) {
  if (next === 'links') showNetwork = true;
  changeView(next,true,record);
  focusGraph();
  highlightGraph(record);
  graphNodes.get(recordKey(record))?.focus({preventScroll:true});
}

function linkMode(network) {
  showNetwork = network;
  changeView('links',true,selected?.kind === 'relation' && selected.data.status === 'supported' ? selected : null);
}

function graphLabels(links, compact) {
  const hint = $('graphHint'), legend = $('legend');
  hint.replaceChildren();
  legend.replaceChildren();
  if (links) {
    if (supportedLinks.length) {
      const tabs = add(hint,'div',undefined,'modes');
      for (const [value,name] of [[true,'联系网络'],[false,'逐条查看 '+counts.relation]]) {
        const tab = button(tabs,name,()=>linkMode(value));
        tab.setAttribute('aria-pressed',String(value === showNetwork));
      }
    }
    if (showNetwork) {
      add(hint,'span','有依据 '+supportedLinks.length+' 条');
      for (const kind of Object.keys(relationTypes)) {
        if (!supportedLinks.some(link => link.type === kind)) continue;
        const color = canvas.querySelector('[data-type="'+kind+'"] .arrow').getAttribute('stroke');
        const key = add(legend,'span',relationTypes[kind],'lineKey');
        key.style.setProperty('--key',color);
      }
    } else {
      add(hint,'span','联系不表示充分精化');
      add(legend,'span','有依据','lineKey');
      add(legend,'span','待确认','lineKey pending');
      add(legend,'span','已否定','lineKey rejected');
    }
  } else if (counts.group) {
    add(hint,'strong',inFrame.size + ' 项目标参与精化');
    if (activeGroups.length) add(hint,'span',activeGroups.length+' 组成立','lineKey');
    if (counts.group > activeGroups.length)
      add(hint,'span',(counts.group-activeGroups.length)+' 组待确认','lineKey pending');
    const remainder = counts.goal - inFrame.size;
    if (remainder) button(hint,'其他目标 '+remainder+' ›',()=>changeView('goal',true,null,true),'quiet');
    if (counts.group > 1) {
      const picker = add(hint,'select');
      picker.id = 'branchPicker';
      picker.setAttribute('aria-label','定位精化组');
      add(picker,'option','定位分支').value = '';
      for (const g of refinements) {
        const caption = g.group_id+' · '+g.parent_id+' · '+goalTitle(g.parent_id);
        add(picker,'option',caption).value = g.group_id;
      }
      picker.onchange = () => {
        if (!picker.value) { fitGraph(); highlightGraph(); return; }
        const record = recordsByKey.get('group:'+picker.value);
        if (document.body.classList.contains('reading')) openRecord(record,{reveal:true});
        else {
          selected = record;
          focusGraph();
          highlightGraph(record);
        }
      };
    }
    add(legend,'strong','AND');
    add(legend,'span','组内全部满足');
    if (hasAlternatives) {
      add(legend,'strong','OR');
      add(legend,'span','任选一个成立组');
    }
    if (counts.group > activeGroups.length) add(legend,'span','虚线为候选精化，尚未成立','pendingText');
  } else {
    add(hint,'strong',counts.goal+' 项目标');
    add(hint,'span','暂无精化组');
  }
  add(legend,'span',links && showNetwork ? '点击连线查看依据 · 联系不表示充分精化'
    : compact ? '点按查看原文' : '点击查看原文 · 拖动平移 · 双击空白处还原','gesture');
  $('fitDag').textContent = isOverview() ? '适应全图' : '适应宽度';
}

function isOverview() {
  return diagramView === 'network' || (diagramView === 'svg' && counts.group);
}

function drawGraph() {
  const links = view === 'links';
  const compact = links ? !showNetwork && $('browserPanel').clientWidth < 930 :
    (window.innerWidth < 980 || (!counts.group && $('browserPanel').clientWidth < 1080));
  const mode = links && showNetwork ? 'network' : (compact ? 'compact_' : '') + (links ? 'relations_svg' : 'svg');
  if (diagramView === mode) return;
  diagramView = mode;
  canvas.innerHTML = payload[mode === 'network' ? 'relations_svg' : mode];
  const graphic = canvas.querySelector('svg');
  const network = graphic.querySelector('.network');
  if (mode === 'network') {
    graphic.setAttribute('viewBox',network.getAttribute('viewBox'));
    graphic.replaceChildren(graphic.querySelector('style'),...network.childNodes);
  } else {
    // The offline file includes its own masthead, overview and detail sections.
    const box = graphic.viewBox.baseVal;
    const bottom = links ? box.y+box.height : Number(graphic.dataset.frameBottom);
    box.y = network ? Number(network.dataset.detailTop) : 120;
    box.height = bottom-box.y;
    network?.remove();
  }
  graphLabels(links,compact);
  graphic.setAttribute('aria-label',links ? '目标联系' : counts.group ? '精化框架' : '目标总览');
  if (counts.group && !links) for (const node of graphic.querySelectorAll('.loose-node')) node.remove();
  graphNodes = new Map();
  for (const element of canvas.querySelectorAll('.record')) {
    const {destination,goal,group,candidate,ref,relation,wire,endpoint} = element.dataset;
    const kind = destination || goal || ref || endpoint ? 'goal' : group || candidate ? 'group' : 'relation';
    const record = recordsByKey.get(kind+':'+(destination || goal || ref || endpoint || group || candidate || wire || relation));
    if (!destination && !ref) graphNodes.set(recordKey(record),element);
    const follow = event => {
      event.preventDefault();
      openRecord(record,{reveal:true,jump:Boolean(destination)});
    };
    element.onclick = follow;
    element.onkeydown = event => {
      if (event.key === 'Enter' || event.key === ' ') follow(event);
    };
    if (!links || showNetwork) {
      element.onpointerenter = event => { if (event.pointerType === 'mouse' && !pan) highlightGraph(record); };
      element.onpointerleave = () => highlightGraph();
      element.onfocus = () => highlightGraph(record);
      element.onblur = () => highlightGraph();
    }
  }
  graphEdges = [...canvas.querySelectorAll('[data-group-edge],[data-candidate-edge]')];
}

function highlightGraph(preview) {
  $('focusDag').disabled = !selected || !graphNodes.has(recordKey(selected));
  const reading = !document.body.classList.contains('diagram-wide') &&
    (!mobile.matches || document.body.classList.contains('reading'));
  const current = preview || (reading ? selected : null);
  if (diagramView === 'network') {
    const related = new Set();
    for (const r of supportedLinks) {
      if (current && [r.source_id,r.target_id,r.relation_id].includes(current.id)) {
        related.add('goal:'+r.source_id);
        related.add('goal:'+r.target_id);
        related.add('relation:'+r.relation_id);
      }
    }
    for (const [key,element] of graphNodes) {
      element.classList.toggle('selected', Boolean(current && key === recordKey(current)));
      element.classList.toggle('dim',related.size > 0 && !related.has(key));
    }
    const hint = $('legend').querySelector('.gesture');
    if (current?.kind === 'relation') {
      const r = current.data;
      hint.textContent = [r.relation_id,r.source_id,'→',r.target_id,'·',relationTypes[r.type]].join(' ');
    } else hint.textContent = '点击连线查看依据 · 联系不表示充分精化';
    return;
  }
  if (view === 'links') {
    for (const [key,element] of graphNodes) {
      element.classList.toggle('selected', Boolean(current && key === recordKey(current)));
    }
    for (const node of $('dagCanvas').querySelectorAll('[data-destination]')) {
      const match = current?.kind === 'relation' && node.dataset.destination === current.data.target_id &&
        node.dataset.status === current.data.status;
      node.classList.toggle('selected', match);
    }
    return;
  }
  const relevant = new Set(), nodes = new Set();
  if (current?.kind === 'group') relevant.add(current.id);
  if (current?.kind === 'goal') {
    // Preview all linked ancestors and descendants, keeping pending paths dashed.
    for (const up of [true,false]) {
      const seen = new Set([current.id]), queue = [current.id];
      for (const gid of queue) {
        for (const group of refinements) {
          if (up ? !group.child_ids.includes(gid) : group.parent_id !== gid) continue;
          relevant.add(group.group_id);
          for (const other of up ? [group.parent_id] : group.child_ids) {
            if (!seen.has(other)) {
              seen.add(other);
              queue.push(other);
            }
          }
        }
      }
    }
  }
  for (const group of refinements) {
    if (!relevant.has(group.group_id)) continue;
    nodes.add('group:'+group.group_id);
    for (const gid of [group.parent_id,...group.child_ids]) nodes.add('goal:'+gid);
  }
  for (const [key,element] of graphNodes) {
    const match = current && key === recordKey(current);
    element.classList.toggle('selected',Boolean(match));
    element.classList.toggle('dim',nodes.size > 0 && !nodes.has(key) && !match);
  }
  for (const edge of graphEdges) {
    const match = relevant.has(edge.dataset.groupEdge || edge.dataset.candidateEdge);
    edge.classList.toggle('highlight',match);
    edge.classList.toggle('dim',relevant.size > 0 && !match);
  }
}

const canvas = $('dagCanvas');
let pan = null;
function scaleGraph(scale, pointer=null) {
  const graphic = canvas.querySelector('svg');
  if (!graphic || !canvas.clientWidth) return;
  const rect = canvas.getBoundingClientRect(), before = graphic.getBoundingClientRect();
  const x = pointer?.clientX ?? rect.left + rect.width/2;
  const y = pointer?.clientY ?? rect.top + rect.height/2;
  const u = (x-before.left)/before.width, v = (y-before.top)/before.height;
  dagScale = Math.min(3,Math.max(.01,scale));
  graphic.style.width = (graphic.viewBox.baseVal.width * dagScale)+'px';
  graphic.style.height = (graphic.viewBox.baseVal.height * dagScale)+'px';
  $('actualScale').textContent = Math.round(dagScale*100)+'%';
  $('zoomOut').disabled = dagScale <= .01;
  $('zoomIn').disabled = dagScale >= 3;
  const after = graphic.getBoundingClientRect();
  canvas.scrollBy(after.left+after.width*u-x,after.top+after.height*v-y);
  canvas.classList.toggle('pannable',canvas.scrollHeight>canvas.clientHeight+1 || canvas.scrollWidth>canvas.clientWidth+1);
}

function fitGraph(readable=false) {
  const graphic = canvas.querySelector('svg');
  if (!graphic || !canvas.clientWidth) return;
  const box = graphic.viewBox.baseVal;
  const width = canvas.clientWidth;
  let scale = Math.min(1.35,(width-4)/box.width);
  if (isOverview()) {
    scale = Math.min(scale,(canvas.clientHeight-4)/box.height);
    if (readable && scale < .58 && !mobile.matches) scale = Math.max(.7,Math.min(1,(width-8)/box.width));
  }
  scaleGraph(scale);
  // On vertical reading views the first pass may have added a scrollbar.
  if (canvas.clientWidth < width && !isOverview()) scaleGraph(Math.min(scale,(canvas.clientWidth-4)/box.width));
  canvas.scrollTo(0,0);
  if (readable && isOverview() && canvas.scrollWidth > width+2) {
    const root = graphic.querySelector('.root-node');
    if (root) {
      const bounds = root.getBBox();
      canvas.scrollLeft = (bounds.x + bounds.width/2)*dagScale-width/2;
    }
  }
  if ($('branchPicker')) $('branchPicker').value = '';
}

function focusGraph() {
  const node = selected && graphNodes.get(recordKey(selected));
  if (!node || !canvas.clientWidth) return;
  const neighbors = [node];
  if (selected.kind === 'group' && isOverview()) {
    for (const gid of [selected.data.parent_id,...selected.data.child_ids])
      neighbors.push(graphNodes.get('goal:'+gid));
  }
  if (diagramView === 'network' && selected.kind === 'relation') {
    for (const gid of [selected.data.source_id,selected.data.target_id])
      neighbors.push(graphNodes.get('goal:'+gid));
  }
  const boxes = neighbors.map(el => el.getBBox());
  const left = Math.min(...boxes.map(b=>b.x)), right = Math.max(...boxes.map(b=>b.x+b.width));
  const top = Math.min(...boxes.map(b=>b.y)), bottom = Math.max(...boxes.map(b=>b.y+b.height));
  const fit = Math.min((canvas.clientWidth-42)/(right-left),(canvas.clientHeight-36)/(bottom-top));
  const context = neighbors.length>1 && fit>=.74;
  if (context) scaleGraph(Math.min(1.15,fit));
  else if (dagScale < .8 && isOverview()) scaleGraph(1);
  const graphic = canvas.querySelector('svg'), box = graphic.viewBox.baseVal;
  const center = context ? [(left+right)/2,(top+bottom)/2] :
    [boxes[0].x+boxes[0].width/2,boxes[0].y+boxes[0].height/2];
  canvas.scrollTo((center[0]-box.x)*dagScale-canvas.clientWidth/2,(center[1]-box.y)*dagScale-canvas.clientHeight/2);
  if ($('branchPicker')) $('branchPicker').value = '';
}

function setFocusButton(focus) {
  $('focusMode').setAttribute('aria-pressed',String(focus));
  $('focusMode').setAttribute('aria-label',focus ? '退出专注看图' : '专注看图');
  $('focusMode').title = focus ? '退出专注看图 (Esc)' : '专注看图';
}

function toggleFocusMode() {
  const focus = document.body.classList.toggle('focus-mode');
  const restoreReader = !focus && document.body.classList.contains('reading');
  setFocusButton(focus);
  setWide(!mobile.matches && !restoreReader);
  drawGraph();
  highlightGraph();
  fitGraph();
  if (restoreReader) focusGraph();
}

canvas.addEventListener('dragstart',event => event.preventDefault());
canvas.addEventListener('dblclick',event => {
  if (!event.target.closest('.record')) fitGraph();
});
canvas.addEventListener('wheel',event => {
  if (!event.ctrlKey && !event.metaKey) return;
  event.preventDefault();
  scaleGraph(dagScale*Math.exp(-Math.sign(event.deltaY)*.14),event);
},{passive:false});
canvas.addEventListener('pointerdown',event => {
  if (event.pointerType === 'touch' || event.button !== 0 || !canvas.classList.contains('pannable')) return;
  pan = {id:event.pointerId, x:event.clientX, y:event.clientY, left:canvas.scrollLeft, top:canvas.scrollTop};
});
canvas.addEventListener('pointermove',event => {
  if (!pan || pan.id !== event.pointerId) return;
  if (!event.buttons) { finishPan(); return; }
  const dx = event.clientX-pan.x, dy = event.clientY-pan.y;
  if (!pan.moved && Math.hypot(dx,dy) < 5) return;
  if (!pan.moved) {
    pan.moved = true;
    canvas.setPointerCapture(pan.id);
    canvas.classList.add('panning');
  }
  canvas.scrollTo(pan.left-dx,pan.top-dy);
});
function finishPan() {
  if (pan?.moved) {
    canvas.classList.remove('panning');
    highlightGraph();
  }
  pan = null;
}
window.addEventListener('pointerup',finishPan);
window.addEventListener('pointercancel',finishPan);

function initialSelection() {
  let id;
  try { id = decodeURIComponent(location.hash.slice(1)); } catch { /* Ignore invalid fragments. */ }
  return records.find(record => record.id === id);
}

function offerResume(record) {
  if (!record) return;
  const resume = $('resumeReview');
  resume.hidden = false;
  resume.textContent = '继续上次审核 · '+record.id;
  resume.onclick = () => openRecord(record,{jump:true,reveal:true});
}

try { offerResume(recordsByKey.get(localStorage.getItem(locationKey))); } catch { /* Optional position. */ }
document.querySelector('.more').addEventListener('click',event => {
  if (event.target.closest('button')) event.currentTarget.open = false;
});
$('scope').textContent = modelTitle;
document.title = 'GoalForge · ' + modelTitle;
$('version').textContent = model.version;
if (payload.report.readiness === 'blocked') {
  const banner = $('blocked');
  banner.hidden = false;
  banner.textContent = '部分依据仍需核对。';
  const priority = questions.find(record => issuesFor(record).some(issue => issue.blocking));
  button(banner, '查看影响审核的记录', () => openRecord(priority || overall,{reveal:true,jump:true}), 'quiet');
}

$('search').oninput = event => {
  query = event.target.value.trim().toLocaleLowerCase();
  kindFilter = statusFilter = typeFilter = groupFilter = '';
  unrecorded = outsideOnly = false;
  selected = null;
  if (!query && isDiagram(view)) setWide(!mobile.matches);
  drawControls();
  refreshResults({resetScroll:true});
  if (showingDiagram()) fitGraph(true);
};
$('reviewFirst').onclick = () => openRecord(nextUnrecorded(),{reveal:true});
$('briefButton').onclick = () => showInfo('brief');
$('scopeButton').onclick = () => showInfo('scope');
$('reviewSummary').onclick = () => showInfo('summary');
$('closeInfo').onclick = () => $('infoDialog').close();
$('zoomIn').onclick = () => scaleGraph(dagScale*1.25);
$('zoomOut').onclick = () => scaleGraph(dagScale/1.25);
$('focusDag').onclick = focusGraph;
$('fitDag').onclick = () => { fitGraph(); highlightGraph(); };
$('actualScale').onclick = () => scaleGraph(1);
$('focusMode').onclick = toggleFocusMode;
$('wideGraph').onclick = () => {
  if (document.body.classList.contains('diagram-wide')) openRecord(selected,{reveal:true});
  else goBack();
};
$('exportGraph').onclick = () => openExport('model',view === 'links' ? 'relations-svg' : 'model-svg');
window.addEventListener('resize', () => {
  if (!showingDiagram()) return;
  setWide(!mobile.matches && (!document.body.classList.contains('reading') || document.body.classList.contains('focus-mode')));
  drawGraph();
  highlightGraph();
  fitGraph(true);
  if (!mobile.matches && document.body.classList.contains('reading')) focusGraph();
});
$('importButton').onclick = () => {
  pendingImport = null;
  $('confirmImport').disabled = true;
  $('importFile').value = '';
  $('importStatus').textContent = '替换前可以导出当前草稿。';
  $('importDialog').showModal();
};
$('closeImport').onclick = () => $('importDialog').close();
$('importFile').onchange = async () => {
  pendingImport = null;
  $('confirmImport').disabled = true;
  const file = $('importFile').files[0];
  if (!file) return;
  try {
    if (file.size > 5*1024*1024) throw new Error('文件超过 5 MB。');
    const data = JSON.parse(await file.text());
    if (file !== $('importFile').files[0]) return;
    const errors = SimpleReview.validate(data,model,bound,data.status==='submitted');
    if (errors.length) throw new Error(errors.join(' '));
    pendingImport = data;
    $('importStatus').textContent = `版本一致，包含 ${data.entries.length} 项意见。确认后替换当前草稿。`;
    $('confirmImport').disabled = false;
  } catch (error) {
    if (file === $('importFile').files[0]) $('importStatus').textContent = error.message+' 当前草稿保持原样。';
  }
};
$('confirmImport').onclick = () => {
  if (!pendingImport) return;
  feedback = pendingImport;
  pendingImport = null;
  persist();
  $('importDialog').close();
  refreshResults();
};
document.addEventListener('keydown', event => {
  if (document.querySelector('dialog[open]')) return;
  if (event.key === 'Escape') {
    if (document.body.classList.contains('focus-mode')) toggleFocusMode();
    else if ((mobile.matches || showingDiagram()) && document.body.classList.contains('reading')) goBack();
  }
  if (event.key === '/' && !event.ctrlKey && !event.metaKey && !event.altKey &&
      !['INPUT','TEXTAREA','SELECT'].includes(event.target.tagName)) {
    event.preventDefault();
    if (document.body.classList.contains('focus-mode')) toggleFocusMode();
    document.body.classList.remove('reading');
    $('search').focus();
  }
});
window.addEventListener('hashchange', () => {
  const record = initialSelection();
  if (record) openRecord(record,{jump:true,reveal:true});
});
window.addEventListener('beforeunload', event => {
  if (storageProblem && (feedback.entries.length || Object.keys(feedback.form_drafts).length || feedback.note)) {
    event.preventDefault();
    event.returnValue = '';
  }
});
window.addEventListener('beforeprint', () => {
  const report = $('printReport');
  report.replaceChildren();
  add(report,'h1',modelTitle);
  add(report,'p','版本 '+model.version+' · 待人工审核');
  for (const [kind,label] of [['goal','目标清单'],['relation','目标联系'],['group','目标层级']]) {
    const list = modelRecords.filter(record => record.kind === kind);
    if (!list.length) continue;
    add(report,'h2',label);
    for (const record of list) drawRecord(add(report,'section'),record,true);
  }
  add(report,'h2','资料范围');
  listText(report,model.limitations);
});

const previous = initialSelection();
if (previous) {
  const savedView = history.state?.record === recordKey(previous) &&
    views.some(([id]) => id === history.state?.view) ? history.state.view : '';
  if (savedView === 'links' && typeof history.state.showNetwork === 'boolean') showNetwork = history.state.showNetwork;
  if (savedView) changeView(savedView,false,previous);
  openRecord(previous,{jump:!savedView,reveal:Boolean(location.hash)});
}
else {
  const linkedView = new URLSearchParams(location.search).get('view');
  const initialView = (history.state?.view || linkedView) === 'links' && payload.relations_svg ? 'links'
    : counts.group ? 'graph' : counts.relation ? 'links' : questions.length ? 'issues' : 'goal';
  changeView(initialView);
}
