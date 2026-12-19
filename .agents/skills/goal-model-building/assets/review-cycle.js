// All review writes are explicit actions against a verified, version-bound local service.
(() => {
  const config = localConfig;
  const dialog = $('cycleDialog'), body = $('cycleBody'), actions = $('cycleActions');
  const comparison = payload.comparison;
  let saving = false;
  const close = () => dialog.close();
  const link = (parent, label, url) => {
    const anchor = add(parent, 'a', label);
    anchor.href = url;
    return anchor;
  };
  const next = (label, handler, primary=false) =>
    button(actions, label, handler, primary ? 'primary' : '');
  function panel(title, caption) {
    $('cycleHeading').textContent = title;
    $('cycleError').textContent = '';
    body.replaceChildren();
    actions.replaceChildren();
    if (caption) add(body, 'p', caption, 'cycleMeta');
    if (!dialog.open) dialog.showModal();
    dialog.scrollTop = 0;
  }
  async function request(action, fields, done) {
    if (saving) return;
    saving = true;
    dialog.setAttribute('aria-busy', 'true');
    $('cycleError').textContent = '';
    const buttons = [...dialog.querySelectorAll('button:enabled,textarea:enabled,select:enabled')];
    buttons.forEach(b => b.disabled = true);
    try {
      const response = await fetch(config.review, {
        method:'POST', credentials:'omit',
        headers:{'Content-Type':'application/json','X-GoalForge-Token':config.token},
        body:JSON.stringify({action, model:bound, ...fields})
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.error || '请核对当前版本');
      done(data);
      return true;
    } catch (error) {
      $('cycleError').textContent = error instanceof TypeError ?
        '未收到本地服务回执。请确认启动窗口仍在运行，并查看版本记录后重试。' : error.message;
    } finally {
      saving = false;
      buttons.forEach(b => b.disabled = false);
      dialog.removeAttribute('aria-busy');
    }
  }
  function offline() {
    add(body, 'h3', '当前为离线预览');
    add(body, 'p', '要自动归档，请双击模型文件夹中的 start-review.cmd，保持启动窗口开启。也可从项目运行 serve_model.py。');
    add(body, 'p', '已在此页填过意见？先保存草稿，再到本地审核页点击「更多 → 导入审核文件」，核对后提交。浏览器草稿不会跨页面自动转移。');
    next('保存草稿', () => { close(); openExport('draft'); }, true);
    next('导出意见', () => { close(); openExport(); });
  }
  function opinions(item, parent) {
    for (const e of item.entries) {
      const part = add(parent, 'section', undefined, 'cycleItem');
      add(part, 'strong', kindNames[e.target_type]+' '+e.target_id+' · '+decisions[e.decision]);
      if (e.comment) add(part, 'p', e.comment);
    }
    if (item.note.trim()) {
      add(parent, 'h3', '整体补充');
      add(parent, 'p', item.note);
    }
  }
  function confirmSubmit() {
    const packet = SimpleReview.packet(feedback, true);
    panel('提交审核', modelTitle+'  ·  '+model.version+'  ·  已记录 '+packet.entries.length+' 项');
    if (!config?.review) return offline();
    const errors = SimpleReview.validate(packet, model, bound, true);
    if (errors.length) {
      add(body, 'p', errors.join(' '));
      for (const key of Object.keys(packet.form_drafts)) recordLink(body, recordsByKey.get(key),'返回未完成的意见 · ');
      next('填写整体意见', () => { close(); showInfo('summary'); });
      next('继续审核', close, true);
      return;
    }
    add(body, 'p', '确认后将意见和修订待办保存到本版的 reviews 文件夹。未审核项保持原状，模型仍待人工审核。', 'cycleHint');
    opinions(packet, body);
    next('返回检查', close);
    next('确认提交', () => request('submit', {packet}, receipt => {
      panel(receipt.duplicate ? '已找到相同提交' : '审核意见已归档',
        modelTitle+'  ·  '+model.version+'  ·  '+new Date(receipt.time).toLocaleString());
      add(body, 'p', receipt.duplicate ? '已复用原记录，没有重复写入。' : '已核对写入的文件。可以现在准备修订，也可以稍后从「版本记录」继续。', 'cycleHint');
      add(body, 'p', receipt.path, 'cyclePath');
      reviewDetails(body, receipt, './');
      next('版本记录', historyView);
      next('准备修订', () => prepare(receipt), true);
      $('saveStatus').textContent = '本次提交已归档 · 可在版本记录中查看';
    }), true);
    next('版本记录', historyView);
  }
  function reviewDetails(parent, item, url) {
    const impact = Object.entries(item.affected).filter(([,ids]) => ids.length)
      .map(([kind,ids]) => kindNames[kind]+' '+ids.join('、'));
    if (impact.length) {
      add(parent, 'h3', '需复核的范围');
      add(parent, 'p', impact.join('  ·  '));
    }
    const links = add(parent,'div',undefined,'cycleLinks');
    for (const [label,name] of [['意见摘要','review-summary.md'],['原始意见','review-feedback.json'],['修订待办','revision-request.json']]) {
      const a = link(links, label, url+'reviews/'+item.id+'/'+name);
      a.target = '_blank';
      a.rel = 'noopener';
    }
  }
  function historyView() {
    panel('版本记录', modelTitle+'  ·  当前 '+model.version);
    if (comparison) next('本轮修改对比', compareView, true);
    if (!config?.review) {
      if (comparison) {
        const links = add(body,'div',undefined,'cycleLinks');
        link(links,comparison.previous+' 模型快照','attachments/previous-model.json');
        link(links,'上轮意见','attachments/review-feedback.json');
        link(links,'修改说明','changes.md');
      }
      return offline();
    }
    request('history', {}, versions => {
      const used = new Set(versions.map(v => v.based_on));
      for (const v of [...versions].reverse()) {
        const current = v.current, latest = v === versions.at(-1);
        const section = add(body,'section',undefined,'cycleItem');
        const head = add(section,'div',undefined,'cycleLinks');
        add(head,'strong', v.version+(current ? ' · 当前' : '')+(latest ? ' · 最新' : ' · 历史'));
        if (!current) link(head, '打开模型', v.url+'goal-model.html');
        if (v.based_on) {
          if (current) button(head,'修改对比',compareView,'quiet');
          else link(head,'修改对比',v.url+'goal-model.html?compare=1');
        }
        if (!v.reviews.length) add(section, 'p', '尚无已提交意见', 'cycleMeta');
        if (current && latest && v.reviews.length > 1) {
          add(section, 'p', '每次修订使用一份提交。请先核对各次意见，必要时合并为一份再提交。', 'cycleMeta');
        }
        for (const item of v.reviews) {
          const detail = add(section, 'details', undefined, 'cycleRecord');
          detail.open = current && item === v.reviews[0];
          add(detail, 'summary',new Date(item.time).toLocaleString()+' · '+item.count+' 项意见'+
            (used.has(item.feedback_sha256) ? ' · 已用于修订' : item.prepared ? ' · 已准备副本' : ''));
          opinions(item, detail);
          reviewDetails(detail, item, v.url);
          if (current && latest) button(detail, item.prepared ? '继续修订' : '准备修订', () => prepare(item), 'primary');
        }
      }
    });
  }
  function prepare(item) {
    request('prepare', {id:item.id}, ({path, form}) => {
      panel('修订工作副本', modelTitle+'  ·  '+model.version+'  →  '+model.version+'.r1');
      opinions(item, body);
      const formBody = add(body, 'form');
      const editor = (parent, label, entry, key) => {
        const box = add(parent, 'label', label);
        const field = add(box, 'textarea');
        field.value = entry[key];
        field.rows = key === 'rationale' ? 4 : 2;
        field.required = true;
        field.oninput = () => entry[key] = field.value;
      };
      const advanced = add(body,'details',undefined,'cycleRecord');
      add(advanced,'summary','交给助手修订或编辑工作副本');
      add(advanced,'p','只改目标短名或需求描述时，请编辑工作副本中的 goal-presentation.json。修改目标含义、证据或关系结构时，按 README.md 修订并重新绑定判断。');
      add(advanced,'p',path,'cyclePath');
      const instruction = '请按 GoalForge 建模规范核对 '+item.path+' 下的审核意见和原文，在 '+path+
        ' 中逐项修订，写明处理结果和关联复核理由。按目标表述规范同步核对目标短名和需求描述，仅调整措辞时保留模型原句。保留原版，完成后告知我回到版本记录生成待审新版。';
      button(advanced,'复制修订指令',async event => {
        const action = event.currentTarget;
        try { await navigator.clipboard.writeText(instruction); action.textContent = '已复制，可发给助手'; }
        catch { const text = add(advanced,'textarea'); text.value = instruction; text.readOnly = true; text.select(); }
      });
      add(advanced,'p','助手完成后，重新打开「版本记录 → 继续修订」读取更新后的副本。');
      const notice = add(formBody,'p','请对照原文填写。未完成时可保存修订草稿，稍后从版本记录继续。', 'cycleHint');
      notice.setAttribute('role','status');
      formBody.oninput = () => { notice.textContent = '有尚未保存的修订。离开前请保存修订草稿。'; };
      const source = link(formBody,'打开原文 ↗','attachments/source.txt');
      source.target = '_blank';
      source.rel = 'noopener';
      for (const entry of form.explanations) {
        editor(formBody,entry.target_id+' · 修改判断依据',entry,'rationale');
      }
      for (const entry of form.dispositions) {
        const label = add(formBody,'label',entry.target_id+' · 处理结果');
        const select = add(label,'select');
        select.required = true;
        for (const [value,title] of [['','请选择'],['addressed','已处理'],['unresolved','待跟进']]) {
          add(select,'option',title).value = value;
        }
        select.value = entry.status;
        select.onchange = () => entry.status = select.value;
        editor(formBody,entry.target_id+' · 处理理由',entry,'reason');
      }
      if (form.assessments.length) add(formBody,'h3','关联复核');
      for (const entry of form.assessments) {
        editor(formBody,kindNames[entry.target_type]+' '+entry.target_id+' · 复核依据',entry,'reason');
      }
      const save = () => request('save-draft', {id:item.id,form}, result => {
        form.sha256 = result.sha256;
        notice.textContent = '修订草稿已写入工作副本。可从版本记录继续修订。';
        draft.textContent = '草稿已保存';
      });
      formBody.addEventListener('input', () => { draft.textContent = '保存修订草稿'; });
      formBody.onsubmit = async e => {
        e.preventDefault();
        if (!await save()) return;
        request('publish',{id:item.id, decision_sha256:form.sha256}, result => {
          panel('待审新版已生成', modelTitle+'  ·  '+result.version);
          add(body,'p','已保留旧版、审核意见和证据。请先查看修改对比，再继续复审。','cycleHint');
          add(body,'p',result.path,'cyclePath');
          next('版本记录',historyView);
          next('打开新版并对比', () => location.assign(result.url+'goal-model.html?compare=1'), true);
        });
      };
      next('版本记录',historyView);
      const draft = next('保存修订草稿', save);
      next('生成待审新版',() => formBody.requestSubmit(),true);
    });
  }
  function compareView() {
    const diff = comparison;
    panel('修改对比', modelTitle+'  ·  '+diff.previous+'  →  '+diff.version+'  ·  待人工审核');
    for (const opinion of diff.opinions) {
      const section = add(body,'section',undefined,'cycleHint');
      add(section,'strong',opinion.label+' '+opinion.id+' · '+opinion.decision+' · '+opinion.status);
      if (opinion.comment) add(section,'p',opinion.comment);
      if (opinion.reason) add(section,'p','处理理由　'+opinion.reason);
    }
    if (diff.note) add(body,'p','整体补充　'+diff.note);
    if (!diff.rows.length) add(body,'p','目标、联系、精化、证据和模型说明均未改变。');
    for (const row of diff.rows) {
      const header = add(body,'div',undefined,'cycleLinks');
      add(header,'h3',row.action+row.label+' '+row.id);
      const record = recordsByKey.get(row.kind+':'+row.id);
      if (record) button(header,'查看并复审 →', () => { close(); openRecord(record,{jump:true,reveal:true}); }, 'quiet');
      for (const field of row.fields) {
        add(body,'strong',field.label);
        const grid = add(body,'div',undefined,'cycleGrid');
        for (const [key,exists,label] of [['before',field.had,'修改前'],['after',field.has,'修改后']]) {
          const cell = add(grid,'div');
          add(cell,'strong',label);
          const value = !exists ? '（无此字段）' : field[key];
          add(cell,'p',typeof value === 'string' ? value : JSON.stringify(value,null,2));
        }
      }
    }
    if (diff.reassessments.length) add(body,'h3','关联复核');
    for (const item of diff.reassessments) add(body,'p',item.target_id+'　'+item.reason);
    const a = link(actions,'查看 Markdown','changes.md');
    a.target = '_blank';
    a.rel = 'noopener';
    next('版本记录',historyView);
    next('继续复审',close,true);
  }
  $('closeCycle').onclick = close;
  dialog.oncancel = e => { if (saving) e.preventDefault(); };
  if (config?.latest && config.latest !== model.version) {
    $('submitReview').textContent = '打开最新版';
    $('submitReview').onclick = () => location.assign('/view/'+config.latest+'/goal-model.html');
    $('version').textContent += ' · 历史';
  } else {
    $('submitReview').onclick = confirmSubmit;
  }
  $('reviewHistory').onclick = historyView;
  if (comparison) {
    $('reviewHistory').textContent = '版本与对比';
    if (new URLSearchParams(location.search).get('compare') === '1') compareView();
  }
})();
