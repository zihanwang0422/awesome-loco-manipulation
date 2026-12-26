"""Fill missing public links without adding papers, changing categories or replacing links."""
import argparse
import base64
from collections import defaultdict
from datetime import timedelta
import html
import ipaddress
import json
import os
from pathlib import Path
import re
import socket
import time
from urllib.parse import quote, urljoin, urlsplit
from urllib.request import HTTPRedirectHandler, Request, build_opener
from xml.etree import ElementTree

import library

REPO = re.compile(r'https://github\.com/([a-z0-9][a-z0-9-]*/[a-z0-9_][\w.-]*)', re.I|re.ASCII)
SKIP = re.compile(r'nerfies|template|project[-_]?page|\.github\.io|^orgs/|^topics/|^sponsors/|^search/|^collections/|^pages/|^site/|^settings/', re.I)
NON_PROJECT = re.compile(
    r'(^|\.)(?:(?:alpha|ar)xiv\.org|github\.com|doi\.org|openreview\.net|huggingface\.co|'
    r'youtube\.com|youtu\.be|bit\.ly|tinyurl\.com|zenodo\.org|forms\.gle|drive\.google\.com|'
    r'docs\.google\.com|creativecommons\.org|shields\.io|ieee\.org|springer\.com|acm\.org|'
    r'repology\.org|simpleicons\.org|openaccess\.thecvf\.com|githubusercontent\.com|nature\.com|pmlr\.press|vimeo\.com|'
    r'researchgate\.net|sagepub\.com|scholar\.google\.com|overleaf\.com|wiley\.com|'
    r'x\.com|twitter\.com|linkedin\.com|dropbox\.com|pypi\.org|figshare\.com|wikipedia\.org)$', re.I)


def homepage(u):
    if not isinstance(u,str) or len(u)>300 or not re.fullmatch(
            r'https://[a-zA-Z0-9.-]+(?:/[a-zA-Z0-9._~/?=+#%&:-]*)?',u):
        return False
    host=urlsplit(u).hostname
    return bool(host and '.' in host and not NON_PROJECT.search(host.rstrip('.'))
                and not re.search(r'nerfies|template|/awesome|/publications/?$|/people/|/badges|/api/',u,re.I)
                and not re.search(r'\.(pdf|zip|png|jpg|mp4|svg|gif|md|git|webp)(?:[?#/]|$)',u,re.I))


def github(u):
    match=REPO.fullmatch(u) if isinstance(u,str) else None
    return bool(match and not SKIP.search(match[1]) and not u.endswith(('.git','.')))


def feeds():
    for folder in ('daily','archive'):
        yield from sorted(Path(folder).rglob('*.json'))


def inventory():
    files={f:Path(f).read_text().splitlines() for f in library.FILES}
    tables,items=library.curated(files)
    for path in feeds():
        for row in json.loads(path.read_text()):
            key=library.identity(row)
            if library.excluded(row['title'],key,row['section']):
                continue
            p=items.setdefault(key,dict(id=key,title=row['title'],paper=row['paper'],github=[],projects=[]))
            p['date']=max(p.get('date',''),row['date'])
            if path.parts[0]=='daily':
                p['arrival']=max(p.get('arrival',''),path.stem)
            for name in ('github','projects'):
                if not p[name]:
                    p[name]=row.get(name,[])
    return items


def missing(row,extra):
    result={}
    for field,valid in [('projects',homepage),('github',github)]:
        if not row.get(field):
            url=next((u for u in extra.get(field,[]) if valid(u)),None)
            if url:result[field]=[url]
    return result


def apply(updates):
    """Work against the latest checkout. Only empty resource slots may change."""
    files={name:Path(name).read_text().splitlines() for name in library.FILES}
    _,rows=library.parse(files)
    changed=defaultdict(int)
    for row in rows:
        extra=updates.get(library.identity(row))
        if not extra:continue
        links=row['github']
        current={'github':[u for u in links if urlsplit(u).hostname=='github.com'],
                 'projects':[u for u in links if urlsplit(u).hostname!='github.com']}
        add=missing(current,extra)
        if not add:continue
        lines=files[row['file']]
        parts=lines[row['line']].rsplit('|',2)
        original=parts[1].strip()
        refs=[] if original in ('','—','-') else [original]
        if 'projects' in add:refs.insert(0,'[Project]('+add['projects'][0]+')')
        if 'github' in add:refs.append('[GitHub]('+add['github'][0]+')')
        parts[1]=' '+'<br>'.join(refs)+' '
        lines[row['line']]='|'.join(parts)
        changed[row['file']]+=1
    _,after=library.parse(files)
    def fixed(records):
        return [{k:v for k,v in row.items() if k!='github'} for row in records]
    if fixed(rows)!=fixed(after) or any(not set(x['github'])<=set(y['github']) for x,y in zip(rows,after)):
        raise ValueError('Unexpected change outside missing links')
    for name,lines in files.items():
        if changed[name]:Path(name).write_text('\n'.join(lines)+'\n')
    for path in feeds():
        data=json.loads(path.read_text())
        for row in data:
            key=library.identity(row)
            add=missing(row,updates.get(key,{}))
            if add and not library.excluded(row['title'],key,row['section']):
                row.update(add)
                library.check(row)
                changed[str(path)]+=1
        if changed[str(path)]:path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n')
    print('Updated rows:',sum(changed.values()))


class NoRedirect(HTTPRedirectHandler):
    def redirect_request(self,*args):
        return None


def public_page(url):
    """Follow only public HTTPS redirects. Never forward API credentials to a project site."""
    from bs4 import BeautifulSoup
    from urllib.error import HTTPError
    for _ in range(4):
        if not homepage(url):return
        host=urlsplit(url).hostname
        addrs=socket.getaddrinfo(host,443)
        if not addrs or not all(ipaddress.ip_address(a[4][0]).is_global for a in addrs):return
        try:
            with build_opener(NoRedirect).open(Request(url,headers={'User-Agent':'Loco-Papers/1.0'}),timeout=7) as r:
                if 'html' not in r.headers.get('Content-Type',''):return
                doc=BeautifulSoup(r.read(800000),'html.parser')
        except HTTPError as e:
            if e.code not in (301,302,303,307,308):return
            url=urljoin(url,e.headers['Location'])
            continue
        title=' '.join(doc.title.stripped_strings) if doc.title else ''
        if re.search(r'\b404\b|not found|access denied|just a moment|sign in',title,re.I):return
        links=[(a['href'],' '.join(a.stripped_strings)+' '+a.get('aria-label','')+' '+a.get('title',''))
               for a in doc.select('a[href]') if re.search('github.com/|(?:alpha|ar)xiv.org/|doi.org/',a['href'])]
        return dict(final=url,title=title,text=' '.join(doc.stripped_strings)[:1200],links=links)


def title_match(title,other):
    full=library.normalized(title)
    name=library.normalized(title.split(':',1)[0])
    target=library.normalized(other)
    return (len(full)>=12 and full in target) or (
        5<=len(name)<=35 and name not in ('robot','model','agent','policy','learning')
        and (target.startswith(name) or (' '+name+' ') in ' '+other.casefold()+' '))


def cites(key,text):
    return bool(re.search(r'(?:(?:alpha|ar)xiv\.org/(?:abs|pdf)/|arxiv:\s*|doi\.org/)'+re.escape(key)+r'(?!\d)',text,re.I))


def matches_page(key,title,page):
    if not page:return False
    first=next((u for u,_ in page['links'][:6] if re.search(r'(?:alpha|ar)xiv\.org/(abs|pdf)/|doi\.org/',u)),None)
    header=page['title']+' '+page['text'][:400]
    if re.search(r'homepage|personal site|publications|about me|personal website|paper_title',page['title'],re.I):
        return False
    if not title_match(title,header) and re.search(
            r'graduate student|ph\.?d\.? student|assistant professor|research interests|postdoc|publications',header,re.I):
        return False
    if len(set(u for u,_ in page['links'] if 'arxiv.org/abs/' in u))>3 and not title_match(title,header):
        return False
    if first and not cites(key,first):
        return library.normalized(title) in library.normalized(header)
    return bool(first or title_match(title,header))


def code_links(page):
    for href,label in page['links'][:10]:
        if re.search(r'implementation|github|source|code|repository',label,re.I) and not re.search(
                'unofficial|website|baseline|template|page source|dependency|related|comparison|other work|attribution',label,re.I):
            match=REPO.match(href)
            if match and github(match[0]):yield match[0]


def metadata(keys):
    from collect import fetch,ARXIV
    out={}
    aids=[k for k in keys if re.fullmatch(r'\d{4}\.\d{4,5}',k)]
    for i in range(0,len(aids),45):
        try:
            time.sleep(3.2)
            xml=ElementTree.fromstring(fetch(ARXIV+','.join(aids[i:i+45])+'&max_results=45'))
            for entry in xml.findall('{*}entry'):
                aid=entry.findtext('{*}id').split('/')[-1].split('v')[0]
                out[aid]=' '.join(entry.findtext('{*}'+field) or '' for field in ('summary','comment'))
        except Exception as exc:
            print('::warning::arXiv metadata unavailable',type(exc).__name__)
    return out


def api(url,token=''):
    headers={'User-Agent':'Loco-Papers/1.0'}
    if token:headers['Authorization']='Bearer '+token
    with build_opener(NoRedirect).open(Request(url,headers=headers),timeout=8) as response:
        return json.loads(response.read(750000))


def urls(text):
    for url in re.findall(r'https?://[a-zA-Z0-9./_~?=+#%&:-]+',html.unescape(text)):
        yield url.replace('http://','https://').rstrip('.,;:!?')


def doi_metadata(key,title):
    record=api('https://api.openalex.org/works/https://doi.org/'+quote(key,safe='/'))
    if not title_match(title,record.get('title') or ''):return key,''
    text=' '.join(record.get('abstract_inverted_index') or {})
    for loc in record.get('locations',[]):
        match=library.AID.search(loc.get('landing_page_url') or '')
        if match:return match[1],text
    return key,text


def discover(key,p,body,alpha,search=None):
    GH='https://api.github.com/repos/'
    if key.startswith('10.'):
        try:
            key,more=doi_metadata(key,p['title'])
            body+=' '+more
        except Exception:pass
    projects=list(p['projects'])
    existing=list(p['github'])
    codes=[]
    for url in urls(body):
        match=REPO.match(url)
        if match and github(match[0]):codes.append(match[0])
        elif homepage(url):projects.append(url)
    if re.fullmatch(r'\d{4}\.\d{4,5}',key):
        if alpha and not existing:
            try:
                from collect import mcp
                result=mcp('tools/call',dict(name='get_paper_code',arguments={'url':'https://arxiv.org/abs/'+key}))
                for entry in result['content']:
                    codes.extend(m[0] for m in REPO.finditer(entry.get('text','')))
            except Exception as e:
                if getattr(e,'code',None) in (401,403,429):alpha.clear()
            time.sleep(1)
        try:
            hf=api('https://huggingface.co/api/papers/'+key)
            if hf.get('id')==key:
                if hf.get('githubRepo'):codes.append(hf['githubRepo'])
                if hf.get('projectPage'):projects.append(hf['projectPage'])
        except Exception:pass
    found={}
    visited=set()
    def inspect_pages():
        for u in list(dict.fromkeys(projects)):
            if len(visited)>=5:break
            if not homepage(u) or u in visited:continue
            visited.add(u)
            try:page=public_page(u)
            except Exception:continue
            if not page or not (u in p['projects'] or matches_page(key,p['title'],page)):continue
            found['projects']=[page['final']]
            return list(code_links(page))
        return []
    preferred=inspect_pages()
    token=os.getenv('GH_TOKEN','')
    searched=[]
    if search and not (existing or preferred or codes):
        search.pop()
        term=key if '.' in key else p['title'][:110]
        try:
            result=api('https://api.github.com/search/repositories?per_page=5&q='+
                       quote('"'+term+'" in:readme fork:false'),token)
            searched=[hit['html_url'] for hit in result['items'] if not hit['private']]
        except Exception as e:
            if getattr(e,'code',None) in (403,429):search.clear()
    for url in list(dict.fromkeys(existing+preferred+codes+searched))[:4]:
        if not github(url):continue
        try:
            repo=url.split('github.com/')[1]
            data=api(GH+repo,token)
            if data['private'] or not github(data['html_url']):continue
            desc=data.get('description') or ''
            if re.search(r'awesome[-_]|paper[-_ ]?(list|collection)|arxiv[-_ ]?daily|reading[-_ ]?list',repo+' '+desc,re.I):continue
            readme=''
            if not found.get('projects') or url not in existing+preferred:
                try:
                    raw=api(GH+repo+'/readme',token)
                    readme=base64.b64decode(raw['content']).decode('utf-8','replace')[:8000]
                except Exception:pass
            if re.search(r'unofficial|not (the )?official|re-?implementation|third.party|my implementation',
                         desc+' '+readme[:700],re.I):continue
            head=desc+' '+readme[:2500]
            if url in preferred and len(set(preferred))>1 and not (title_match(p['title'],head) or cites(key,head)):
                continue
            if url in searched:
                if data.get('fork') or not cites(key,head) or library.normalized(p['title']) not in library.normalized(head):continue
                if not re.search(r'official (?:code|repository|implementation|repo)|our paper',head,re.I):continue
            elif url not in existing+preferred:
                if not title_match(p['title'],repo.split('/')[1]+' '+head[:600]) and not cites(key,head):continue
            found['github']=[data['html_url']]
            if not found.get('projects'):
                if data.get('homepage'):projects.insert(0,data['homepage'].replace('http://','https://'))
                for line in readme.splitlines():
                    if re.search(r'project.?page|website|homepage|github\.io',line,re.I):
                        projects.extend(urls(line))
                inspect_pages()
            break
        except Exception:continue
    return missing(p,found)


def due(items,today):
    # Recent arrivals get priority. Rotate through all older gaps, including old revisions.
    newest,recent,older=[],[],[]
    for key,p in sorted(items.items()):
        if p['github'] and p['projects']:continue
        if max(p.get('arrival',''),p.get('date',''))>=str(today-timedelta(days=1)):
            newest.append(key)
        elif max(p.get('date',''),p.get('arrival',''))>=str(today-timedelta(days=2)):
            recent.append(key)
        else:
            older.append(key)
    result=newest
    for group,limit in [(recent,85),(older,90)]:
        if group:
            start=(today.toordinal()*limit)%len(group)
            result.extend((group[start:]+group[:start])[:limit])
    return result


def run(path, *, preview=False):
    items=inventory()
    keys=due(items,library.today())
    if preview:
        keys=keys[:5]
    bodies=metadata(keys)
    alpha=[True] if os.getenv('ALPHAXIV_API_KEY') else []
    if alpha:
        try:
            from collect import mcp
            mcp('initialize',dict(protocolVersion='2025-11-25',capabilities={},clientInfo=dict(name='paper-list',version='1')))
        except Exception:alpha.clear()
    updates={k:missing({},p) for k,p in items.items() if p['github'] or p['projects']}
    search=list(range(8))
    added=0
    deadline=time.monotonic()+1200
    for i,key in enumerate(keys):
        if time.monotonic()>deadline:
            print('::warning::Time budget reached, remaining links will be retried')
            break
        p=items[key]
        try:
            add=discover(key,p,bodies.get(key,''),alpha,search)
        except Exception as exc:
            print('::warning::Lookup failed for',key[:40],type(exc).__name__)
            continue
        if add:
            updates.setdefault(key,{}).update(add)
            added+=1
        if i%20==0:print('Checked',i+1,'of',len(keys),flush=True)
    print('Papers with verified new links:',added)
    path.write_text(json.dumps(updates,ensure_ascii=False))


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('path',type=Path)
    parser.add_argument('--apply',action='store_true')
    parser.add_argument('--preview',action='store_true')
    args=parser.parse_args()
    if args.apply:apply(json.loads(args.path.read_text()))
    else:run(args.path,preview=args.preview)
