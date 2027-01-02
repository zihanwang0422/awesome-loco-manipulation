'use strict';
const $ = id => document.getElementById(id);
const paths = {
  github:'M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.87c-2.78.6-3.37-1.18-3.37-1.18-.45-1.15-1.11-1.46-1.11-1.46-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.89 1.53 2.34 1.09 2.91.83.09-.65.35-1.09.64-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.69-4.56 4.94.36.31.68.92.68 1.86v2.75c0 .26.18.58.69.48A10 10 0 0 0 12 2Z',
  search:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0Zm-2 5 6 6',
  all:'M4 3v18M9 3v18M14 4l6 16',
  day:'M3 6h18v15H3zM7 3v6m10-6v6M3 11h18M7 15h2m4 0h2',
  month:'M4 6h16v15H4zM8 3v5m8-5v5M4 11h16M8 14h1m3 0h1m3 0h.1M8 17h1m3 0h1m3 0h.1',
  sort:'M4 6h16M4 12h11M4 18h6',
  star:'m12 2 3 6.3 7 1-5 5 1.2 7-6.2-3.4-6.2 3.4 1.2-7-5-5 7-1z',
  arm:'M3 21h12M5 21v-4h8v4M7 17 4 9m7 8L8 9M4 6l9-3 2 4-7 3M8 8a2.5 2.5 0 1 1-5 0 2.5 2.5 0 0 1 5 0ZM15 6l3 4m-3 3 3-3 4 1M15 13l2 3m5-5v3',
  hand:'M7 12V5a1.5 1.5 0 0 1 3 0v5-7a1.5 1.5 0 0 1 3 0v7-6a1.5 1.5 0 0 1 3 0v7-4a1.5 1.5 0 0 1 3 0v8a7 7 0 0 1-12.4 4.5L2.5 14a1.7 1.7 0 0 1 2.6-2.2L7 14z',
  humanoid:'M15 5a3 3 0 1 1-6 0 3 3 0 1 1 6 0ZM3 9l6 2h6l6-2M10 11v4l-3 7m7-11v4l3 7',
  code:'m7 7-5 5 5 5m10-10 5 5-5 5M14 4l-4 16',
  saved:'M6 3h12v18l-6-4-6 4z',
  external:'M6 18 18 6M6 6h12v12',
  sun:'M17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0ZM12 2v2m0 16v2M2 12h2m16 0h2M5 5l1.5 1.5m11 11L19 19M5 19l1.5-1.5m11-11L19 5',
  moon:'M21 14a9 9 0 0 1-11-11 9.2 9.2 0 1 0 11 11Z',
  chevron:'M9 5l7 7-7 7',
  check:'m4 12 5 5L20 6',
  layers:'m2 8 10-5 10 5-10 5zm0 5 10 5 10-5M2 17l10 5 10-5'
};
const icon = (name,size=18) => `<svg aria-hidden="true" width="${size}" height="${size}" viewBox="0 0 24 24"><path d="${paths[name]}" fill="${name==='github'?'currentColor':'none'}" stroke="currentColor" stroke-width="${name==='github'?0:1.8}" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const esc = s => String(s).replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const kind = {New:'新稿',Cross:'交叉投稿',Replacement:'修订',Code:'代码更新',Publication:'正式发表'};
const number = n => n.toLocaleString('en-US');
const link = (url,label) => /^https?:\/\//.test(url) ? `<a href="${esc(url)}" target="_blank" rel="noopener noreferrer" title="${esc(url)}">${label}</a>` : label;
const titles={all:'全部文献',papers:'每周 Paper',projects:'每周开源项目'};
const expanded=new Set();
// Table IDs stay stable for the reports and owner workflow. Number the visible tree in reading order.
const groupOrder=['6','7','2','1','3','8'];
const displayNumber=new Map();
const topicPath=new Map();
let editing;
const icons={all:'all',papers:'day',projects:'github'};
const initialPeriod=new URLSearchParams(location.search).get('period');
let monthly=/^\d{4}-\d{2}$/.test(initialPeriod)||initialPeriod==='month', onlyNew=false;
const pageSize=50;
// Keep source topics intact for search and existing links.
const manipulationGroup='RUA / Manipulation';
const projectGroups=[['','layers'],[manipulationGroup,'arm'],['Dex Hand','hand'],['Humanoid','humanoid']];
const projectGroup=topic=>topic==='RUA'||topic==='Manipulation'?manipulationGroup:topic;
let mode='all', section='', projectFilter='', currentPage=1, db, branches;
const family={'1.2':'Dataset','1.3':'Learning-Based','1.5':'VLA','2.6':'Texture','6.2':'Loco-Manipulation','6.3':'Real2Sim & Parkour','7.4':'MimicGen'};
const theme=()=>document.documentElement.dataset.theme==='dark'?'dark':'light';
function themeButton(){
  $('theme').innerHTML=icon(theme()==='light'?'moon':'sun',19);
  $('theme').title=$('theme').ariaLabel=theme()==='dark'?'切换浅色模式':'切换深色模式';
}
themeButton();
$('theme').onclick=()=>{
  document.documentElement.dataset.theme=theme()==='dark'?'light':'dark';
  try{localStorage.setItem('loco.theme',theme())}catch{}
  themeButton();
};
function label(key){
  return displayNumber.get(key)+' '+db.topics[key][0];
}
function buildTree(){
  const roots=db.groups.map((name,i)=>({name,id:String(i+1),children:[]}));
  const nodes=Object.fromEntries(roots.map(n=>[n.id,n]));
  for(const [key,[name,g]] of Object.entries(db.topics).sort(([a],[b])=>a.localeCompare(b,'en',{numeric:true}))){
    let parent=roots[g-1];
    const parts=key.split('.');
    for(let i=1;i<parts.length;i++){
      const id=parts.slice(0,i+1).join('.');
      if(!nodes[id]){
        nodes[id]={id,name:family[id]||db.topics[id]?.[0]||name,children:[]};
        parent.children.push(nodes[id]);
      }
      parent=nodes[id];
    }
  }
  // Keep legacy section IDs for saved bookmarks and daily feeds.
  nodes[3].children.push(nodes[4],nodes[5]);
  const ordered=groupOrder.map(k=>nodes[k]).filter(n=>n.children.length||db.topics[n.id]);
  function numberTree(items,prefix='',parents=[]){
    items.forEach((n,i)=>{
      const code=prefix+(i+1);
      displayNumber.set(n.id,code);
      const path=parents.at(-1)===n.name?parents:[...parents,n.name];
      topicPath.set(n.id,code+' '+path.join(' › '));
      numberTree(n.children,code+'.',path);
    });
  }
  displayNumber.clear();
  topicPath.clear();
  numberTree(ordered);
  return ordered;
}
function withinTopic(key,id){
  return key===id||displayNumber.get(key)?.startsWith(displayNumber.get(id)+'.');
}
function matches(p,id){
  return !id||p.sections.some(k=>withinTopic(k,id));
}
function branch(n,depth=0){
  const selected=n.id===section;
  const child=n.children.length>0;
  const toggle=depth===0&&child;
  const open=!toggle||expanded.has(n.id);
  const count=(mode==='papers'?db.papers:db.items).filter(p=>matches(p,n.id)).length;
  const head=`<button class="nav tree ${selected?'active':''}" data-section="${n.id}" aria-pressed="${selected}" ${toggle?'aria-expanded="'+open+'"':''}>
  ${toggle?icon('chevron',15):'<i></i>'}<span><b class="section-no">${displayNumber.get(n.id)}</b>${esc(n.name)}</span><small>${count}</small></button>`;
  return head+(child&&open?'<div class="nest">'+n.children.map(c=>branch(c,depth+1)).join('')+'</div>':'');
}
function navigation(){
  for(const [id,title] of Object.entries(titles)){
    const b=$(id);
    b.className='nav'+(mode===id?' active':'');
    b.setAttribute('aria-pressed',mode===id);
    b.innerHTML=icon(icons[id])+'<span>'+title+'</span><small>'+number((id==='all'?db.items:db[id]).length)+'</small>';
    b.onclick=()=>change(id);
  }
  const projects=mode==='projects';
  $('directions').textContent=projects?'项目分类':'研究方向';
  $('groups').classList.toggle('project-groups',projects);
  $('groups').innerHTML=projects?projectGroups.map(([name,symbol])=>
    `<button class="nav" data-topic="${name}" aria-pressed="false">${icon(symbol)}<span>${name||'全部项目'}</span><small></small></button>`
  ).join(''):branches.map(n=>branch(n)).join('');
}
function showPeriod(){
  db.papers=monthly?db.month:db.week;
  $('periods').hidden=mode!=='papers';
  $('week').setAttribute('aria-pressed',!monthly);
  for(const button of $('periods').querySelectorAll('[data-month]')){
    button.setAttribute('aria-pressed',monthly&&button.dataset.month===db.monthKey);
  }
  const search=mode==='all'?'':'?view='+mode+(mode==='papers'&&monthly?'&period='+db.monthKey:'');
  history.replaceState(null,'',location.pathname+search);
  navigation();refresh();
}
function change(tab){
  $('notice').hidden=true;
  mode=tab; section=projectFilter=''; $('query').value='';
  $('code').setAttribute('aria-pressed','false');
  document.querySelector(mode==='papers'?'.refine':'.tools').append($('code'));
  $('code').hidden=mode==='projects';
  $('projectTools').hidden=mode!=='projects';
  $('projectOrder').value='stars';
  $('projectDate').value='';
  showPeriod();
}
$('groups').onclick=e=>{
  if(mode==='projects'){
    const group=e.target.closest('[data-topic]');
    if(group){projectFilter=group.dataset.topic;refresh()}
    return;
  }
  const b=e.target.closest('[data-section]'); if(!b)return;
  const key=b.dataset.section;
  $('notice').hidden=true;
  if(expanded.delete(key)){
    if(withinTopic(section,key))section='';
  }else{
    if(b.hasAttribute('aria-expanded'))expanded.add(key);
    section=section===key?'':key;
  }
  navigation();refresh();
  $('groups').querySelector('[data-section="'+key+'"]')?.focus({preventScroll:true});
};
function projectPage(url){
  if(!/^https?:\/\//i.test(url))return false;
  try{
    const {hostname,pathname}=new URL(url);
    return !/(^|\.)(arxiv\.org|alphaxiv\.org|github\.com|doi\.org|openreview\.net)$/i.test(hostname)
      && !/\.pdf\/?$/i.test(pathname);
  }catch{return false}
}
function sharePaperLinks(rows){
  // The same paper may have richer metadata in another view.
  const links=new Map();
  for(const p of rows){
    const info=links.get(p.id)||{};
    info.project ||= p.projects.find(projectPage);
    // A few older entries put a GitHub Pages homepage in the paper column.
    if(!info.project && /^https?:\/\/[^/]+\.github\.io\//i.test(p.paper) && projectPage(p.paper)){
      info.project=p.paper;
    }
    if(!info.github && p.github.length)info.github=p.github;
    links.set(p.id,info);
  }
  for(const p of rows){
    const info=links.get(p.id);
    p.homepage=info.project;
    if(!p.github.length && info.github)p.github=info.github;
  }
}
function abstractBlock(p){
  if(!p.abstract){
    if(p.brief)return `<div class="abstract"><strong>题名导读</strong><p>${esc(p.brief)}</p></div>`;
    return `<div class="abstract">${p.awaitingTranslation?'摘要翻译中':'暂未获取原文摘要'}</div>`;
  }
  return `<button type="button" class="abstract abs-toggle" aria-expanded="false" lang="zh-CN">
    <span class="abs-copy"><strong>摘要</strong>${esc(p.abstract)}</span>
    ${icon('chevron',16)}
  </button>`;
}
const abstractSizing=new ResizeObserver(entries=>{
  for(const {target} of entries){
    const button=target.parentElement;
    if(!button?.isConnected||button.getAttribute('aria-expanded')==='true')continue;
    const fits=target.scrollHeight<=target.clientHeight+1;
    button.disabled=fits;
    if(fits)button.removeAttribute('aria-expanded');
    else button.setAttribute('aria-expanded','false');
  }
});
function bookmark(p){
  const saved=p.included;
  const current=saved?p.sections:[p.section];
  const path=esc(current.map(k=>topicPath.get(k)).join(' · '));
  const categories=current.map(k=>`<span class="bookmark-topic" data-membership="${esc(k)}"><span class="section-no">${displayNumber.get(k)}</span> ${esc(db.topics[k][0])}</span>`).join('');
  const picker=`<span class="bookmark-picker">${saved?'':'<small>推荐</small>'}<span class="bookmark-topics">${categories}</span>${icon('chevron',14)}</span>`;
  const status=`<span class="bookmark-state">${icon(saved?'check':'saved',16)}${saved?'已收藏':'收藏'}</span>`;
  if(saved){
    const tip='已收藏 · '+path+' · 修改分类';
    return `<div class="bookmark"><button class="save" data-save="${p.saveKey}" title="${tip}" aria-label="${tip}" aria-haspopup="dialog">${picker}${status}</button></div>`;
  }
  return `<div class="bookmark">
    <button class="choose" data-choose="${p.saveKey}" title="选择收藏分类 · ${path}" aria-label="选择收藏分类，推荐 ${path}" aria-haspopup="dialog">${picker}</button>
    <button class="save" data-save="${p.saveKey}" title="收藏到 ${path}" aria-label="收藏到 ${path}">${status}</button>
  </div>`;
}
function paperLink(p){
  if(/^\d{4}\.\d{4,5}$/.test(p.id)){
    return link('https://www.alphaxiv.org/abs/'+p.id,'alphaXiv');
  }
  if(!/^https?:\/\//.test(p.paper)||p.paper===p.homepage||p.github.includes(p.paper))return '';
  // Older entries sometimes store a title search instead of a paper URL.
  try{
    const {hostname,pathname}=new URL(p.paper);
    const alpha=/(^|\.)alphaxiv\.org$/i.test(hostname);
    if((alpha||/(^|\.)arxiv\.org$/i.test(hostname))&&/^\/search(?:\/|$)/i.test(pathname))return '';
    return link(p.paper,alpha?'alphaXiv':'Paper');
  }catch{return ''}
}
function card(p){
  const weekly=mode==='papers';
  const title=esc(p.title.replace('$η_0$','η₀'));
  const heading=p.homepage?link(p.homepage,title+icon('external',16)):title;
  const urls=[paperLink(p)];
  p.github.forEach((u,i)=>urls.push(link(u,icon('github',16)+'GitHub'+(i?' '+(i+1):''))));
  return `<article><div class="paper-top"><div class="meta"><time>${esc(weekly?[p.date,p.basis].filter(Boolean).join(' '):p.month||'持续更新')}</time>${weekly?'<span>'+(p.kind==='Publication'?'出版与索引':kind[p.kind])+'</span>':''}
  ${p.venue?'<span>'+esc(p.venue)+'</span>':''}</div>${bookmark(p)}</div>
  <h3>${heading}</h3>${weekly&&!monthly?abstractBlock(p):''}<div class="links">${urls.join('')}</div></article>`;
}
function projectRows(query){
  const date=$('projectDate').value;
  const newest=$('projectOrder').value==='new';
  $('projectWeek').setAttribute('aria-pressed',!date);
  const params=new URLSearchParams({view:'projects'});
  if(projectFilter)params.set('topic',projectFilter);
  if(date)params.set('date',date);
  if(newest)params.set('sort','new');
  history.replaceState(null,'',location.pathname+'?'+params);
  const matching=db.projects.filter(p=>(!date||p.date===date)&&query.every(q=>p.text.includes(q)));
  for(const b of $('groups').querySelectorAll('[data-topic]')){
    const topic=b.dataset.topic;
    b.setAttribute('aria-pressed',topic===projectFilter);
    b.querySelector('small').textContent=number(topic?matching.filter(p=>p.group===topic).length:matching.length);
  }
  const rows=projectFilter?matching.filter(p=>p.group===projectFilter):matching;
  // The published list is already ordered by stars. Sort the filtered copy only.
  if(newest)rows.sort((a,b)=>b.createdAt.localeCompare(a.createdAt));
  return rows;
}
function projectCard(p){
  const url='https://github.com/'+p.repo;
  return `<article class="project">
    <div class="meta"><time datetime="${esc(p.createdAt)}" title="创建日期（北京时间）">${esc(p.date)}</time>
      ${projectFilter?'':'<span class="tag">'+esc(p.group)+'</span>'}
      <span class="stars" aria-label="${p.stars} Stars">${icon('star',15)}${number(p.stars)}</span></div>
    <h3>${link(url,icon('github',18)+'<span>'+esc(p.repo)+'</span>'+icon('external',15))}</h3>
    <p>${esc(p.summary)}</p>
  </article>`;
}
function pagination(page,total){
  const bar=$('pagination');
  bar.hidden=total<2;
  if(bar.hidden){bar.replaceChildren();return}
  // Keep the first and last pages visible and use at most seven slots.
  let pages;
  if(total<=7)pages=Array.from({length:total},(_,i)=>i+1);
  else if(page<=4)pages=[1,2,3,4,5,null,total];
  else if(page>=total-3)pages=[1,null,total-4,total-3,total-2,total-1,total];
  else pages=[1,null,page-1,page,page+1,null,total];
  const prev='<button aria-label="上一页" data-page="'+(page-1)+'" '+(page===1?'disabled':'')+'>'+icon('chevron',16)+'<span>上一页</span></button>';
  const next='<button aria-label="下一页" data-page="'+(page+1)+'" '+(page===total?'disabled':'')+'><span>下一页</span>'+icon('chevron',16)+'</button>';
  const buttons=pages.map(n=>n===null?'<span aria-hidden="true">…</span>':
    '<button data-page="'+n+'" aria-label="第 '+n+' 页"'+(n===page?' aria-current="page"':'')+'>'+n+'</button>');
  bar.innerHTML=prev+buttons.join('')+next;
}
function refresh(requestedPage=1){
  const query=$('query').value.trim().toLowerCase().split(/\s+/);
  const code=$('code').getAttribute('aria-pressed')==='true';
  const repos=mode==='projects';
  const rows=repos?projectRows(query):(mode==='all'?db.items:db.papers).filter(p=>
    matches(p,section)&&(!code||p.github.length)
    &&(mode!=='papers'||!onlyNew||!p.included)
    &&query.every(q=>p.text.includes(q)));
  $('heading').textContent=mode==='papers'&&monthly?'每月 Paper':titles[mode];
  $('range').textContent=mode==='all'?'':repos?db.projectStart+' — '+db.projectEnd:mode==='papers'&&monthly?db.monthKey.replace('-',' 年 ')+' 月汇总':db.start+' — '+db.end;
  $('hint').textContent=section?'当前分类 · '+topicPath.get(section):'';
  $('query').placeholder=repos?'搜索仓库名称、作者或项目用途':mode==='papers'&&!monthly?'搜索标题、摘要、主题或 arXiv ID':'搜索标题、arXiv ID、主题或仓库';
  const total=Math.ceil(rows.length/pageSize);
  currentPage=Math.max(1,Math.min(requestedPage,total));
  const start=(currentPage-1)*pageSize;
  $('count').textContent=number(rows.length)+' 条'+(total>1?' · 第 '+currentPage+' / '+total+' 页':'');
  abstractSizing.disconnect();
  $('list').innerHTML=rows.slice(start,start+pageSize).map(repos?projectCard:card).join('')||'<div class="empty">没有符合条件的条目</div>';
  for(const el of $('list').querySelectorAll('.abs-copy'))abstractSizing.observe(el);
  pagination(currentPage,total);
}
let noticeExpiry;
function notice(message,timeout=0){
  clearTimeout(noticeExpiry);
  $('notice').hidden=false;
  $('notice').textContent=message;
  if(timeout)noticeExpiry=setTimeout(()=>{$('notice').hidden=true},timeout);
}
function chooseCategory(p,clicked){
  const current=p.included?p.sections:[];
  editing={paper:p,current};
  $('categoryHeading').textContent=current.length?'修改收藏分类':'选择收藏分类';
  $('categoryPaper').textContent=p.title;
  $('membership').hidden=current.length<2;
  $('moveFrom').innerHTML=current.map(k=>`<option value="${k}">${esc(label(k))}</option>`).join('');
  const membership=current.includes(clicked)?clicked:current.find(k=>section&&(withinTopic(k,section)));
  if(membership)$('moveFrom').value=membership;
  $('categoryGroup').innerHTML=branches.map(n=>`<option value="${n.id}">${displayNumber.get(n.id)} ${esc(n.name)}</option>`).join('');
  $('applyCategory').textContent=current.length?'保存修改':'收藏到此分类';
  $('category').showModal();
  resetCategory();
}
function resetCategory(){
  const source=$('moveFrom').value;
  const initial=source||editing.paper.section;
  $('currentCategory').textContent=editing.current.length>1?'其他已收藏的分类将保留。':(source?'当前分类 · ':'推荐分类 · ')+label(initial);
  $('categoryGroup').value=branches.find(n=>withinTopic(initial,n.id)).id;
  listCategories();
}
function listCategories(){
  const group=$('categoryGroup').value;
  const source=$('moveFrom').value;
  const recommended=editing.paper.section;
  const ids=[...displayNumber.keys()].filter(k=>db.topics[k]&&withinTopic(k,group));
  $('categoryOptions').innerHTML=ids.map(k=>{
    const current=editing.current.includes(k);
    const selected=k===(source||recommended);
    const tag=current?'已收藏':k===recommended?'推荐':'';
    const parent=k.slice(0,k.lastIndexOf('.'));
    const heading=family[parent]&&k===ids.find(id=>id.startsWith(parent+'.'))?
      `<div class="cat-family">${displayNumber.get(parent)} ${esc(family[parent])}</div>`:'';
    return `${heading}<label><input type="radio" name="targetCategory" value="${k}" ${selected?'checked':''} ${current&&!selected?'disabled':''}>
      <span>${esc(label(k))}</span>${tag?'<small>'+tag+'</small>':''}</label>`;
  }).join('');
  const options=$('categoryOptions');
  options.scrollTop=0;
  const checked=options.querySelector(':checked');
  if(checked)checked.parentElement.scrollIntoView({block:'nearest'});
  canApply();
}
function canApply(){
  const chosen=$('categoryOptions').querySelector(':checked')?.value;
  $('applyCategory').disabled=!chosen||editing.current.includes(chosen);
}
$('moveFrom').onchange=resetCategory;
$('categoryGroup').onchange=listCategories;
$('categoryOptions').onchange=canApply;
$('cancelCategory').onclick=$('closeCategory').onclick=()=>$('category').close();
$('categoryForm').onsubmit=e=>{
  e.preventDefault();
  const destination=$('categoryOptions').querySelector(':checked')?.value;
  if(!destination||editing.current.includes(destination))return;
  $('category').close();
  collect(editing.paper,destination,$('moveFrom').value);
};
// Web edits take effect before any network access. Only identifiers and section
// numbers leave the browser. Each operation has a stable ID for offline replay.
const prefix='loco.library.v1.';
const edits=new Map();
const published=new Map();
let syncing=false,retryTimer,storageFailed=false;
const sameTopics=(a,b)=>a.length===b.length&&a.every(k=>b.includes(k));
function indexPaper(p){
  p.text=[p.title,p.id,p.abstract||p.brief||'',p.abstractOriginal||'',p.topic,p.venue||'',p.date||'',...p.github,...p.sections.map(label),...p.sections.map(k=>db.groups[db.topics[k][1]-1])].join(' ').toLowerCase();
}
function stats(){
  $('stats').innerHTML=`<span><strong>${number(db.items.length)}</strong> 条已收录</span><span>近七天 <strong>${db.week.length}</strong> 篇论文</span><span><strong>${db.projects.length}</strong> 个开源项目</span>`;
}
function persist(edit){
  edits.set(edit.id,edit);
  try{localStorage.setItem(prefix+edit.id,JSON.stringify(edit))}catch{storageFailed=true}
}
function applyEdit(edit,render){
  const key=edit.paper;
  let item=db.items.find(r=>r.saveKey===key);
  if(!item){
    // Keep enough metadata to display an offline selection after the week rolls over.
    item={...edit.row,saveKey:key,stars:0};
    sharePaperLinks([item]);
    db.items.unshift(item);
  }
  for(const list of [db.items,db.week,...Object.values(db.months)]){
    for(const p of list)if(p.saveKey===key){
      p.included=true;
      p.sections=edit.sections.slice();
      indexPaper(p);
    }
  }
  if(!render)return;
  stats();navigation();
  if(mode==='projects')return;
  if(section||(onlyNew&&mode==='papers')||$('query').value||(mode==='all'&&!edit.source)){
    refresh(currentPage);
  }else{
    // Keep scroll, text selection and expanded abstracts intact.
    const button=$('list').querySelector('[data-save="'+key+'"]');
    if(button)button.closest('.bookmark').outerHTML=bookmark(item);
  }
}
function collect(p,destination='',source=''){
  const target=destination||p.section;
  const sections=source?p.sections.map(k=>k===source?target:k):[target];
  if(!db.topics[target]||!sections.includes(target))return;
  const {id,title,paper,month,github,projects}=p;
  const edit={id:crypto.randomUUID(),time:Date.now(),paper:p.saveKey,source,destination:target,
    sections,row:{id,title,paper,month,github,projects},state:'local'};
  persist(edit);
  applyEdit(edit,true);
  notice((source?'已移至 ':'已收藏到 ')+label(target),2200);
  syncEdits();
}
function syncIndicator(){
  const records=[...edits.values()];
  const local=records.filter(e=>e.state==='local').length;
  const delayed=records.filter(e=>e.state==='queued'&&Date.now()-e.time>45000).length;
  const conflicts=records.filter(e=>e.state==='conflict').length;
  $('sync').hidden=!storageFailed&&!local&&!delayed&&!conflicts;
  $('sync').querySelector('span').textContent=[
    storageFailed?'浏览器存储不可用，未同步的操作关闭页面后可能丢失。':'',
    local?'已保存在此浏览器，'+local+' 项待同步。':'',
    delayed?'本机已接收，'+delayed+' 项仍在后台同步。':'',
    conflicts?conflicts+' 项与线上分类冲突，已保留本页修改。':''
  ].join('');
  $('retry').hidden=!local;
  $('retry').disabled=syncing;
}
async function localPost(path,data){
  const reply=await fetch('http://127.0.0.1:18771/'+path,{
    method:'POST',headers:{'Content-Type':'application/json','X-Loco-Papers':'save'},
    referrerPolicy:'unsafe-url',keepalive:true,signal:AbortSignal.timeout(5000),body:JSON.stringify(data)
  });
  if(!reply.ok)throw Error('Local sync unavailable');
  return reply.json();
}
async function syncEdits(){
  if(syncing)return;
  clearTimeout(retryTimer);
  syncing=true;
  try{
    for(const e of edits.values()){
      if(e.state!=='local')continue;
      const {id,paper,source,destination}=e;
      const result=await localPost('save',{id,paper,source,destination});
      if(!['queued','done','conflict'].includes(result.state))throw Error('Unexpected response');
      persist({...e,state:result.state});
    }
    const queued=[...edits.values()].filter(e=>e.state==='queued');
    for(let i=0;i<queued.length;i+=100){
      const batch=queued.slice(i,i+100);
      const states=await localPost('status',{ids:batch.map(e=>e.id)});
      for(const e of batch){
        const state=states[e.id]||'local';
        if(state!==e.state)persist({...e,state});
      }
    }
    reconcile();
    const records=[...edits.values()];
    if(records.some(e=>e.state==='local'))retryTimer=setTimeout(syncEdits,100);
    else if(records.some(e=>e.state==='queued'))retryTimer=setTimeout(syncEdits,15000);
  }catch{
    // The owner service may be offline. Reconnect on demand or when the tab returns.
  }finally{
    syncing=false;syncIndicator();
  }
}
function reconcile(){
  const byPaper=new Map();
  for(const edit of edits.values()){
    if(!byPaper.has(edit.paper))byPaper.set(edit.paper,[]);
    byPaper.get(edit.paper).push(edit);
  }
  for(const [key,history] of byPaper){
    const last=history.at(-1);
    if(last.state!=='done'||!sameTopics(published.get(key)||[],last.sections))continue;
    for(const e of history){
      edits.delete(e.id);
      try{localStorage.removeItem(prefix+e.id)}catch{}
    }
  }
}
function restoreEdits(){
  for(const p of db.items)published.set(p.saveKey,p.sections.slice());
  const history=[];
  try{
    for(const key of Object.keys(localStorage).filter(k=>k.startsWith(prefix))){
      const e=JSON.parse(localStorage.getItem(key));
      if(e&&key===prefix+e.id&&/^[a-f0-9]{24}$/.test(e.paper)&&e.sections?.every(k=>db.topics[k]))history.push(e);
    }
  }catch{storageFailed=true}
  for(const e of history.sort((a,b)=>a.time-b.time))edits.set(e.id,e);
  reconcile();
  for(const e of edits.values())applyEdit(e,false);
}
window.addEventListener('storage',event=>{
  if(!db||!event.key?.startsWith(prefix))return;
  if(!event.newValue){edits.delete(event.key.slice(prefix.length));syncIndicator();return}
  const edit=JSON.parse(event.newValue);
  if(!edits.has(edit.id))applyEdit(edit,true);
  edits.set(edit.id,edit);
  syncIndicator();
});
$('retry').onclick=syncEdits;
window.addEventListener('online',syncEdits);
document.addEventListener('visibilitychange',()=>{if(!document.hidden&&db)syncEdits()});
async function getData(){
  // A slow connection must not erase locally saved selections. Keep a
  // last-known-good snapshot of the public index for offline reloads.
  const url='index.json?schema=webbookmarks1';
  let cache;
  try{cache=await caches.open('loco-public-index-v1')}catch{}
  try{
    const response=await fetch(url,{cache:'no-cache'});
    if(!response.ok)throw Error('Index unavailable');
    const data=await response.json();
    if(cache&&data.items&&data.papers)cache.put(url,new Response(JSON.stringify(data))).catch(()=>{});
    return data;
  }catch(error){
    const cached=await cache?.match(url);
    if(!cached)throw error;
    notice('当前离线，正在显示上次读取的论文库。',4000);
    return cached.json();
  }
}
function populate(data){
  db=data;
  branches=buildTree();
  const now=new Date(Date.now()+8*3600000).toISOString().slice(0,10);
  // Keep the exact seven complete days of the published snapshot until refresh.
  const recent=p=>p.date>=db.start&&p.date<=db.end;
  db.week=db.papers.filter(recent);
  const current=db.end.slice(0,7);
  db.months={'2026-12':data.december||[]};
  if(data.january)db.months['2027-01']=data.january;
  if(current!=='2026-12')db.months[current]=data.currentMonth||[];
  db.monthKey=Object.hasOwn(db.months,initialPeriod)?initialPeriod:current;
  db.month=db.months[db.monthKey];
  db.papers=monthly?db.month:db.week;
  const offset=(iso,n)=>new Date(Date.parse(iso)+n*86400000).toISOString().slice(0,10);
  db.projectEnd=db.end;
  db.projectStart=db.start;
  db.projects=db.projects.filter(p=>p.createdAt&&recent(p));
  $('projectDate').innerHTML='<option value="">选择日期</option>'+Array.from({length:7},(_,i)=>{
    const date=offset(db.projectEnd,-i);
    return '<option value="'+date+'">'+date.slice(5)+(date===now?' · 今天':date===offset(now,-1)?' · 昨天':'')+'</option>';
  }).join('');

  const rows=db.items.concat(db.week,...Object.values(db.months));
  sharePaperLinks(rows);
  for(const p of rows)indexPaper(p);
  restoreEdits();
  for(const p of db.projects){
    p.group=projectGroup(p.topic);
    p.text=[p.repo,p.topic,p.summary].join(' ').toLowerCase();
  }
  db.items.sort((a,b)=>b.month.localeCompare(a.month)||b.stars-a.stars);
  stats();
}
async function start(){
  document.querySelectorAll('[data-icon]').forEach(e=>e.innerHTML=icon(e.dataset.icon));
  populate(await getData());
  syncEdits();
  $('query').oninput=()=>refresh();
  $('projectWeek').onclick=()=>{$('projectDate').value='';refresh()};
  $('projectDate').onchange=$('projectOrder').onchange=()=>refresh();
  $('week').onclick=()=>{monthly=false;showPeriod()};
  const template=$('dec');
  template.parentElement.style.flexWrap='wrap';
  const buttons=Object.keys(db.months).sort().reverse().map(key=>{
    const button=document.createElement('button');
    button.dataset.month=key;
    button.textContent=key.replace('-',' 年 ')+' 月';
    button.onclick=()=>{
      db.monthKey=key;
      db.month=db.months[key];
      monthly=true;
      showPeriod();
    };
    return button;
  });
  template.replaceWith(...buttons);
  $('unread').onclick=()=>{
    onlyNew=!onlyNew;
    $('unread').setAttribute('aria-pressed',onlyNew);
    refresh();
  };
  $('code').onclick=()=>{$('code').setAttribute('aria-pressed',$('code').getAttribute('aria-pressed')!=='true');refresh()};
  $('pagination').onclick=e=>{
    const b=e.target.closest('button[data-page]');
    if(!b||b.disabled||b.hasAttribute('aria-current'))return;
    refresh(Number(b.dataset.page));
    $('heading').focus({preventScroll:true});
    $('heading').scrollIntoView({block:'start'});
  };
  $('list').onclick=e=>{
    const toggle=e.target.closest('.abs-toggle');
    if(toggle){
      const selection=window.getSelection();
      if(e.detail&&selection&&!selection.isCollapsed&&selection.containsNode(toggle,true))return;
      const open=toggle.getAttribute('aria-expanded')!=='true';
      toggle.setAttribute('aria-expanded',String(open));
      if(!open&&toggle.getBoundingClientRect().top<0)toggle.closest('article').scrollIntoView({block:'start'});
      return;
    }
    const b=e.target.closest('[data-save],[data-choose]');
    if(!b||b.disabled)return;
    const key=b.dataset.save||b.dataset.choose;
    const p=(mode==='all'?db.items:db.papers).find(item=>item.saveKey===key);
    if(!p)return;
    if(b.dataset.choose||p.included)chooseCategory(p,e.target.closest('[data-membership]')?.dataset.membership);
    else collect(p);
  };
  document.addEventListener('keydown',e=>{if(e.key==='/'&&document.activeElement!==$('query')){e.preventDefault();$('query').focus()}});
  const q=new URLSearchParams(location.search);
  change(q.has('day')?'papers':['papers','projects'].includes(q.get('view'))?q.get('view'):'all');
  if(mode==='projects'){
    const topic=projectGroup(q.get('topic'));
    if(projectGroups.some(([name])=>name===topic))projectFilter=topic;
    if(q.get('sort')==='new')$('projectOrder').value='new';
    const date=q.get('date');
    if([...$('projectDate').options].some(o=>o.value===date))$('projectDate').value=date;
    refresh();
  }
}
start().catch(e=>{$('stats').textContent='目录加载失败，请刷新重试。';console.error(e)});
