"""Read owner bookmarks. Publish only verified public paper metadata, never library data."""
import json
import os
import re
import time
from collections import defaultdict
from pathlib import Path
from urllib.request import HTTPRedirectHandler, build_opener
from xml.etree import ElementTree

import library

ARXIV = re.compile(r'\d{2}(?:0[1-9]|1[0-2])\.\d{4,5}')
REVIEW = re.compile(
    r'\b(?:this|our|a|an|systematic|literature|comprehensive|scoping|critical|concise) '
    r'(?:survey|review|tutorial|meta-analysis|monograph)\b|'
    r'\b(?:we|this (?:paper|article|work)) (?:systematically |comprehensively )?'
    r'(?:survey|surveys|review|reviews) (?:recent|the|prior|existing|current|advances|methods|works|progress|research|literature)\b|'
    r'\b(?:this paper|this work|we) (?:provides?|presents?|offers?|give[s]?) (?:a |an )?'
    r'(?:comprehensive |systematic |unified )?(?:overview|review|survey)\b', re.I)


def read_library(call):
    response = call('list_library', {'include_papers': True})
    folders = json.loads(response)['folders']
    if not folders or any('papers' not in f or len(f['papers'])>f['paper_count'] or
                          (len(f['papers'])!=f['paper_count'] and not f.get('papers_truncated'))
                          for f in folders):
        raise ValueError('Incomplete library response')
    return folders


def public_entries(folders):
    entries = {}
    for folder in folders:
        if folder['type']=='default-publications':
            continue
        for p in folder['papers']:
            if p.get('type')!='public':
                continue
            key = re.sub(r'^(\d{4}\.\d{4,5})v\d+$',r'\1',p['universal_paper_id'])
            row = entries.setdefault(key, {'title':' '.join(p['title'].split()),'hints':set()})
            row['hints'].add(folder['name'].casefold())
    return entries


def dex_section(title, abstract='', fallback='2.5'):
    """Classify a hand paper by its contribution, irrespective of policy family."""
    t = re.sub(r'[-–—_]', ' ', title.casefold())
    dataset = re.search(r'data ?sets?|bench(?:mark(?:ing)?)?s?\b|testbed|evaluation suite|数据集', t)
    introduces_data = re.search(
        r'\b(?:we (?:introduce|release|present|collect)|this (?:paper|work) introduces) '
        r'[^.]{0,75}\b(?:dataset|benchmark)\b', abstract, re.I)
    if dataset or introduces_data:
        return '2.3'
    if re.search(r'retarget|重定向|tele ?op(?:eration)? (?:with|for|augmented)', t):
        return '2.2'
    if re.search(r'robotic thumb|robotic skin|robotic finger design|tactile (?:skin|glove) for', t):
        return '2.1'
    if (re.search(r'data (?:engine|generation|collection|curation|synthesis)|'
                  r'egocentric|ego centric|\bego\b|第一视角', t) or re.search(r'\bEgo[A-Z0-9]', title)):
        return '2.3'
    if re.search(r'tele ?op|遥操作', t):
        return '2.2'
    if re.search(r'\bhardware\b(?! grounded)|actuator|prosthetic (?:robotic )?hand|'
                 r'robotic hand design|design of (?:\w+ ){0,4}hands?\b|'
                 r'(?:design|co design).{0,48}dexterous hand|robot finger design|'
                 r'(?:low cost|open source|tendon driven|anthropomorphic|underactuated).{0,48}(?:hand|finger)|'
                 r'(?:^|: )(?:a |an |novel )[^:]{0,45}tactile sensor\b|'
                 r'(?:capacitive |multifunctional .{0,40})tactile sensor\b|'
                 r'(?:dense|wearable) .{0,25}tactile sensor\b|tactile sensors on|硬件', t):
        return '2.1'
    if re.search(r'deformable|cloth\b|garment|可变形',t):
        return '2.6.2'
    if re.search(r'tactile|haptic|touch|触觉',t):
        return '2.6.1'
    if re.search(r'grasp|抓取',t):
        return '2.4'
    return fallback


def classify(title, abstract, hints):
    """Prefer a task or embodiment over a method. Folder hints stay in memory."""
    t = title.casefold().replace('-', ' ')
    h = ' '.join(sorted(hints)).replace('_',' ').replace('-',' ')
    context = t+' '+abstract.casefold().replace('-',' ')
    def has(expr, text=t):
        return bool(re.search(expr,text))
    bench = has('benchmark|dataset|testbed|bench[: ]|evaluation suite')
    agent = has(r'robot use agent|agentic|coding agent|code as polic|robot agent|\brua|rua[: ]|robotic harness')
    humanoid = has('humanoid|whole body|biped|人形',t+' '+h) or has(r'\bwbc\b',h)
    dex = has(r'dexter|dex hand|in hand|tactile|dexhand|egodex|egohands?|dexgrasp|robot(?:ic)? hands?\b|multi ?finger|hand (?:pose )?(?:retarget|teleop)|灵巧|触觉',t+' '+h)
    if dex and (has('humanoid hands?') or not has('humanoid|whole body|loco manipulation|biped',t)):
        return dex_section(title,abstract)
    if agent:
        return '1.2.1' if bench else '1.8'
    if has('quadruped|four legged',context) and has('manipulat|pushing|grasp',t):
        return '5'
    if has('mobile manipulat|移动操作') and not humanoid:
        return '4'
    if has('table tennis|ping pong|pingpong'): return '6.5.1'
    if has('badminton'): return '6.5.3'
    if has('tennis'): return '6.5.2'
    if has('soccer|football'): return '6.5.4'
    if has('basketball'): return '6.5.5'
    if has('parkour'): return '6.3.3'
    if has('elevation map|terrain mapping'): return '6.3.1'
    if has('navigation|path planning|\bvln\b|导航'): return '3.3'
    if humanoid and bench: return '6.6'
    if has('simulator|physics engine|simulation framework|robot dynamics|模拟器|仿真器'): return '8.6'
    if has('real ?2 ?sim|real to sim'): return '6.3.4' if humanoid else '1.7'
    if has('sim ?2 ?real|sim to real|domain randomization|reality gap'): return '8.5'
    if has('locomotion|legged|biped|行走') and not has('manipulat'):
        if has('perceptive|vision|visual|depth|terrain'): return '6.3.2'
        if has('generalist|world model'): return '3.4'
        if has('cross embod'): return '3.5'
        if has('multi agent|multi robot'): return '3.6'
        return '3.1'
    if has('motion synthesis|motion generation|text to motion|motion authoring'):
        return '7.4.2' if has('latent|diffusion') else '7.4.1'
    if humanoid:
        for pattern,section in [('teleop','6.2.1'),('retarget','6.2.2'),('force|compliance','6.2.4'),
                                ('vla|vision language','6.2.5'),('world model|world action|wam','6.2.6'),
                                ('foundation|generalist','6.4'),('sports|skateboard|dodgeball','6.5'),
                                ('manipulat|object interaction|grasp|contact','6.2.3')]:
            if has(pattern): return section
        return '6.1'
    if bench: return '1.2.1' if has('bench|evaluat|testbed') else '1.2.2'
    if has('data generation|data engine|data synthesis'): return '1.2.3'
    if has('egocentric|ego centric'): return '1.2.4'
    if has('world model|world action|wam|世界模型',t+' '+h): return '1.6'
    if has('vla|vision language action|foundation polic'): return '1.5.1' if has('action expert') else '1.5.2'
    if has('vlm|vision language model'): return '1.5.3'
    if has('diffusion|flow matching|flow polic'): return '1.4'
    if has('planning|optimization|model based'): return '1.1'
    if has('sim ?2 ?real',h): return '8.5'
    if has('simulator',h): return '8.6'
    if has('agent',h): return '1.8'
    if has('locomotion',h): return '3.1'
    if has('nav',h): return '3.3'
    if has(r'reinforcement|actor critic|\brl\b|policy gradient',t+' '+h): return '1.3.1'
    if has('robot use agents|robot use agent|agentic robot',context): return '1.8'
    if has(r'vision language action|\bvlas?\b',context): return '1.5.2'
    if has('imitation|manipulat|robot polic|demonstration|robot learning|操作',context+' '+h): return '1.3.2'
    return None


def metadata(keys):
    """Require an exact public arXiv identifier and an abstract for new entries."""
    from collect import ARXIV as api, fetch
    records = {}
    for i in range(0,len(keys),35):
        if i:
            time.sleep(3.2)
        part = keys[i:i+35]
        try:
            page = ElementTree.fromstring(fetch(api+','.join(part)+'&max_results=35'))
            for entry in page.findall('{*}entry'):
                aid = entry.findtext('{*}id').split('/')[-1].split('v')[0]
                if aid in part:
                    records[aid] = tuple(' '.join((entry.findtext('{*}'+k) or '').split())
                                         for k in ('title','summary','comment'))
        except Exception:
            print('::warning::Public metadata lookup incomplete. Will retry.')
    # The export API can lag behind the public abstract page.
    from bs4 import BeautifulSoup
    for key in [k for k in keys if k not in records][:20]:
        try:
            time.sleep(3.2)
            page=BeautifulSoup(fetch('https://arxiv.org/abs/'+key),'html.parser')
            identifier=page.select_one('meta[name="citation_arxiv_id"]')['content']
            if identifier.split('v')[0]!=key:
                continue
            title=page.select_one('meta[name="citation_title"]')['content']
            summary=page.select_one('blockquote.abstract').get_text(' ',strip=True)
            records[key]=(' '.join(title.split()),' '.join(summary.split()),'')
        except Exception:
            continue
    return records


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self, *args):
        return None


def project_code(text):
    """Only read an explicitly cited public Pages site, with no API credentials."""
    from bs4 import BeautifulSoup
    match=re.search(r'https://[A-Za-z0-9-]+\.github\.io(?:/[\w./~-]*)?(?=[\s,;)}\]]|[.!]?(?:\s|$))',text)
    if not match:
        return [],''
    url=match[0].rstrip('.,')
    if not url.endswith('/') and '.' not in url.split('/')[-1]:
        url+='/'
    try:
        with build_opener(NoRedirect).open(url,timeout=10) as response:
            doc=BeautifulSoup(response.read(1200000),'html.parser')
        for anchor in doc.select('a[href^="https://github.com/"]'):
            label=anchor.get_text(' ',strip=True)+' '+anchor.get('aria-label','')
            if re.search(r'\b(code|github|implementation|repository)\b',label,re.I) and not re.search(
                    'website|page source|template|nerfies|baseline|dependency',label+' '+anchor['href'],re.I):
                return [url],anchor['href']
        return [url],''
    except Exception:
        return [],''


def links(key, text, call):
    from collect import GH, fetch
    github=[]
    projects,author_code=project_code(text)
    text=author_code+' '+text
    try:
        code = call('get_paper_code',{'url':'https://www.alphaxiv.org/abs/'+key})
        text += ' '+' '.join(re.findall(r'github_url:\s*(https://github\.com/\S+)',code))
    except Exception:
        print('::warning::Code lookup unavailable')
    for repo in dict.fromkeys(re.findall(r'https://github\.com/([\w.-]+/[\w.-]+)',text,re.I)):
        repo = repo.rstrip('.').removesuffix('.git')
        if re.search(r'github\.io$|/awesome[-_]|/[^/]*template',repo,re.I):
            continue
        try:
            data=json.loads(fetch(GH+repo,os.getenv('GH_TOKEN','')))
            url=data['html_url']
            if not data['private'] and re.fullmatch(r'https://github\.com/[\w.-]+/[\w.-]+',url):
                github.append(url)
                break
        except Exception:
            continue
    return github,projects


def prepare(files,folders,call):
    tables,curated = library.curated(files)
    existing={library.normalized(r['title']) for r in curated.values()}
    entries=public_entries(folders)
    pending={k:p for k,p in entries.items() if k not in curated and library.normalized(p['title']) not in existing
             and not library.excluded(p['title'],k)}
    info=metadata([k for k in pending if ARXIV.fullmatch(k)])
    weekly={library.identity(r):r for r in library.read_feed('daily',library.week_end(library.today()))}
    additions=[]
    unresolved=0
    for k,p in pending.items():
        title,abstract,comment=info.get(k,('','',''))
        if not abstract or not title:
            unresolved+=1
            continue
        if library.excluded(title,k) or REVIEW.search(title+' '+abstract):
            continue
        norm=library.normalized(title)
        if norm in existing:
            continue
        week=weekly.get(k,{})
        section=week.get('section') or classify(title,abstract,p['hints'])
        if section not in tables or library.excluded(title,k,section):
            unresolved+=1
            continue
        url='https://www.alphaxiv.org/abs/'+k
        github,projects=links(k,abstract+' '+comment,call)
        record=dict(title=title.replace('|','｜').replace('<','＜').replace('>','＞'),
                    month='20'+k[:2]+'-'+k[2:4],date=str(library.today()),kind='New',paper=url,
                    section=section,github=github or week.get('github',[]),projects=projects or week.get('projects',[]))
        try:
            library.check(record)
        except ValueError:
            unresolved+=1
            continue
        existing.add(norm)
        additions.append(record)
    return additions,unresolved


def apply(files, additions):
    tables,rows=library.parse(files)
    seen={library.identity(r) for r in rows}
    titles={library.normalized(r['title']) for r in rows}
    slots=defaultdict(list)
    for p in additions:
        library.check(p)
        key=library.identity(p)
        norm=library.normalized(p['title'])
        if key in seen or norm in titles: continue
        name,start,year,_,_=tables[p['section']]
        same=[r for r in rows if r['section']==p['section']]
        pos=next((r['line'] for r in same if r['month']<=p['month']),same[-1]['line']+1 if same else start)
        refs=[f'[Project]({u})' for u in p['projects']]+[f'[GitHub]({u})' for u in p['github']]
        prefix=p['month'][:4]+' | ' if year else ''
        date=p['month'].replace('-','.')
        link=f"[arXiv {date}]({p['paper']})"
        line=f"| {prefix}**{p['title']}** | {link} | "+('<br>'.join(refs) or '—')+' |'
        slots[name,pos].append((p['month'],line))
        titles.add(norm)
        seen.add(key)
    for (name,pos),batch in sorted(slots.items(),reverse=True):
        files[name][pos:pos]=[line for _,line in sorted(batch,reverse=True)]
    return sum(map(len,slots.values()))


def main():
    from collect import mcp
    def call(name,args):
        result=mcp('tools/call',dict(name=name,arguments=args))
        return result['content'][0]['text']
    mcp('initialize',dict(protocolVersion='2025-11-25',capabilities={},clientInfo=dict(name='paper-list',version='1')))
    folders=read_library(call)
    if any(f.get('papers_truncated') for f in folders):
        print('::warning::Truncated bookmark window. Retry after confirmed imports are cleared.')
    files={n:Path(n).read_text().splitlines() for n in library.FILES}
    additions,unresolved=prepare(files,folders,call)
    count=apply(files,additions)
    if count:
        library.curated(files)
        for name,lines in files.items():
            data='\n'.join(lines)+'\n'
            if Path(name).read_text()!=data:
                Path(name).write_text(data)
    print('New public references:',count)
    if unresolved:
        print('::warning::References requiring verification or retry:',unresolved)


if __name__=='__main__':
    main()
