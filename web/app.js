'use strict';
const $ = id => document.getElementById(id);
const paths = {
  github:'M12 2a10 10 0 0 0-3.16 19.49c.5.09.68-.22.68-.48v-1.87c-2.78.6-3.37-1.18-3.37-1.18-.45-1.15-1.11-1.46-1.11-1.46-.91-.62.07-.61.07-.61 1 .07 1.53 1.03 1.53 1.03.89 1.53 2.34 1.09 2.91.83.09-.65.35-1.09.64-1.34-2.22-.25-4.55-1.11-4.55-4.94 0-1.09.39-1.98 1.03-2.68-.1-.25-.45-1.27.1-2.65 0 0 .84-.27 2.75 1.02a9.6 9.6 0 0 1 5 0c1.91-1.29 2.75-1.02 2.75-1.02.55 1.38.2 2.4.1 2.65.64.7 1.03 1.59 1.03 2.68 0 3.84-2.34 4.69-4.56 4.94.36.31.68.92.68 1.86v2.75c0 .26.18.58.69.48A10 10 0 0 0 12 2Z',
  search:'M17 10a7 7 0 1 1-14 0 7 7 0 0 1 14 0Zm-2 5 6 6',
  all:'M4 3v18M9 3v18M14 4l6 16',
  day:'M3 6h18v15H3zM7 3v6m10-6v6M3 11h18M7 15h2m4 0h2',
  saved:'M6 3h12v18l-6-4-6 4z',
  paper:'M5 2h9l5 5v15H5zM14 2v6h5M9 12h6m-6 4h5',
  project:'M22 12a10 10 0 1 1-20 0 10 10 0 1 1 20 0ZM2 12h20m-10 10q-9-10 0-20 9 10 0 20Z',
  layers:'m2 8 10-5 10 5-10 5zm0 5 10 5 10-5M2 17l10 5 10-5'
};
const icon = (name,size=18) => `<svg aria-hidden="true" width="${size}" height="${size}" viewBox="0 0 24 24"><path d="${paths[name]}" fill="${name==='github'?'currentColor':'none'}" stroke="currentColor" stroke-width="${name==='github'?0:1.8}" stroke-linecap="round" stroke-linejoin="round"/></svg>`;
const esc = s => String(s).replace(/[&<>"']/g, c=>({'&':'&amp;','<':'&lt;','>':'&gt;','"':'&quot;',"'":'&#39;'}[c]));
const kind = {New:'新稿',Cross:'交叉投稿',Replacement:'修订',Code:'代码更新',Publication:'正式发表'};
const number = n => n.toLocaleString('en-US');
const saved = new Set(JSON.parse(localStorage.getItem('loco.saves')||'[]'));
const latest = p => Object.keys(p.events).sort().pop()||'';
const link = (url,label) => /^https?:\/\//.test(url) ? `<a href="${esc(url)}" target="_blank" rel="noopener noreferrer" title="${esc(url)}">${label}</a>` : label;
const option = (id,text) => new Option(text,id);
const titles = {all:'全部文献',day:'每日更新',saved:'我的收藏'};
let mode='all', limit=30, db, dates;
function topicLabel(key) {
  const prefix = key.startsWith('2.3.')?'Grasping · ':key.startsWith('2.4.')&&!key.endsWith('survey')?'In-Hand · ':'';
  return (key==='surveys'?'':key.replace('.survey','')+' ')+prefix+db.topics[key][0];
}
function change(tab) {
  mode=tab;
  if(tab==='day')history.replaceState(null,'','?day='+$('dates').value);
  else if(location.search)history.replaceState(null,'',location.pathname);
  $('query').value='';
  $('code').setAttribute('aria-pressed',false);
  const options=[option('','全部细分主题')];
  for (const [key,[,group]] of Object.entries(db.topics).sort((a,b)=>a[0].localeCompare(b[0],'en',{numeric:true}))) {
    if(typeof mode!=='number'||mode===group) options.push(option(key,topicLabel(key)));
  }
  $('topic').replaceChildren(...options);
  refresh();
}
function button(b,id,title,count) {
  b.className='nav'+(mode===id?' active':'');
  b.setAttribute('aria-pressed',mode===id);
  b.innerHTML=(titles[id]?icon(id):'')+'<span>'+esc(title)+'</span><small>'+number(count)+'</small>';
  b.onclick=()=>change(id);
}
function card(p) {
  const date = mode==='day' ? $('dates').value : latest(p);
  const tag = date ? `<span>${kind[p.events[date]]}</span>` : '';
  const marked=saved.has(p.id);
  let urls=[];
  const arxiv=/^\d{4}\.\d{4,5}$/.test(p.id);
  if(p.paper) urls.push(link(arxiv?'https://arxiv.org/abs/'+p.id:p.paper,icon('paper',15)+(arxiv?'arXiv':p.paper.includes('/search?')?'检索':'Paper')));
  if(arxiv) urls.push(link('https://www.alphaxiv.org/abs/'+p.id,'αXiv'),link('https://arxiv.org/pdf/'+p.id,'PDF'));
  p.projects.forEach((u,i)=>urls.push(link(u,icon('project',15)+'项目页'+(i?i+1:''))));
  p.github.forEach((u,i)=>urls.push(link(u,icon('github',16)+'GitHub'+(i?i+1:''))));
  return `<article><div class="meta"><time>${esc(date||p.month||'持续更新')}</time>${tag}
  ${p.sections.map(k=>'<span class="tag">'+esc(topicLabel(k))+'</span>').join('')}
  <button class="save" data-save="${esc(p.id)}" aria-pressed="${marked}" aria-label="${marked?'取消收藏':'收藏'}" title="${marked?'取消收藏':'收藏'}">${icon('saved',19)}</button></div>
  <h3>${link(p.paper||p.github[0]||'',esc(p.title.replace('$η_0$','η₀')))}</h3><div class="links">${urls.join('')}</div></article>`;
}
function refresh(more=false) {
  if(more!==true) limit=30;
  const day=$('dates').value;
  const query=$('query').value.trim().toLowerCase().split(/\s+/);
  const code=$('code').getAttribute('aria-pressed')==='true';
  const section=$('topic').value;
  const rows=db.items.filter(p=>
    (mode==='all'||(mode==='saved'&&saved.has(p.id))||(mode==='day'&&p.events[day])||p.groups.includes(mode))&&
    (!code||p.github.length)&&(!section||p.sections.includes(section))&&query.every(q=>p.text.includes(q)));
  $('heading').textContent=titles[mode]||db.groups[mode-1];
  $('dates').hidden=mode!=='day';
  $('hint').textContent=mode==='day'?'按公告或公开事件日期归档，修订保留原论文链接。':mode==='saved'?'收藏保存在当前浏览器中。':'';
  $('count').textContent=number(rows.length)+' 条';
  for(const id of Object.keys(titles)) button($(id),id,titles[id],id==='all'?db.items.length:id==='day'?db.items.filter(p=>p.events[day]).length:saved.size);
  [...$('groups').children].forEach((b,i)=>button(b,i+1,db.groups[i],db.items.filter(p=>p.groups.includes(i+1)).length));
  $('list').innerHTML=rows.slice(0,limit).map(card).join('')||'<div class="empty">没有符合条件的条目</div>';
  $('more').hidden=rows.length<=limit;
}
async function start() {
  document.querySelectorAll('[data-icon]').forEach(e=>e.innerHTML=icon(e.dataset.icon));
  const response=await fetch('index.json',{cache:'no-cache'});
  if(!response.ok)throw new Error('Index unavailable');
  db=await response.json();
  dates=[...new Set(db.items.flatMap(p=>Object.keys(p.events)))].sort().reverse();
  dates.forEach(d=>$('dates').add(option(d,d)));
  db.groups.forEach(()=>$('groups').append(document.createElement('button')));
  db.items.forEach(p=>{
    p.groups=p.sections.map(k=>db.topics[k][1]);
    p.text=[p.title,p.id,...p.github,...p.sections.map(topicLabel),...p.groups.map(g=>db.groups[g-1])].join(' ').toLowerCase();
  });
  db.items.sort((a,b)=>latest(b).localeCompare(latest(a))||b.month.localeCompare(a.month)||b.github.length-a.github.length);
  $('stats').innerHTML=`<span><strong>${number(db.items.length)}</strong> 条文献与资源</span><span><strong>${number(db.items.filter(p=>p.github.length).length)}</strong> 条附代码</span><span>最近收录 <strong>${dates[0]||'—'}</strong></span>`;
  $('query').oninput=refresh;
  $('topic').onchange=refresh;
  $('dates').onchange=()=>{history.replaceState(null,'','?day='+$('dates').value);refresh()};
  $('code').onclick=()=>{$('code').setAttribute('aria-pressed',$('code').getAttribute('aria-pressed')!=='true');refresh()};
  $('more').onclick=()=>{limit+=30;refresh(true)};
  $('list').onclick=e=>{
    const b=e.target.closest('[data-save]');
    if(!b)return;
    const id=b.dataset.save;
    if(!saved.delete(id))saved.add(id);
    localStorage.setItem('loco.saves',JSON.stringify([...saved]));
    refresh(true);
  };
  document.addEventListener('keydown',e=>{
    if(e.key==='/'&&document.activeElement!==$('query')){e.preventDefault();$('query').focus()}
  });
  const requested=new URLSearchParams(location.search).get('day');
  if(dates.includes(requested)) $('dates').value=requested;
  change(requested==='latest'||dates.includes(requested)?'day':'all');
}
start().catch(e=>{$('stats').textContent='目录加载失败，请刷新重试。';console.error(e)});
