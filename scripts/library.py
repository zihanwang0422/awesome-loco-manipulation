"""Build independent curated and weekly views. Only owner selections may add papers to tables."""
import json, re, shutil, unicodedata
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo
import hashlib
import translate
from pathlib import Path
from urllib.parse import urlsplit

FILES = ['manipulation.md','dexterous_manipulation.md','locomotion.md','README.md']
GROUPS = ['Manipulation','Dexterous Hand','Locomotion','Mobile Manipulation','Legged Loco-Manipulation',
          'Whole-Body Control','Motion Synthesis','Supporting Methods']
AID = re.compile(r'(?:arxiv|alphaxiv)\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})',re.I)
URL = re.compile(r'\]\((https?://[^)\s]+)\)')
SECONDARY = re.compile(r'\bsurveys?\b|\b(?:systematic|literature|scoping|comprehensive|a) review\b|综述', re.I)
# These records have non-descriptive titles. Keep later revisions out too.
EXCLUDED_IDS = {'2102.02915','2406.01152','2501.02116','2607.00836','2607.11689','2612.40767',
                '2412.06264','2612.24999','2510.20808','2610.27045','2610.20442','2610.20134',
                '2610.19366','2609.36012','2611.39809','2612.13773','2612.37938'}


# Previously removed papers with titles that do not identify their application.
EXCLUDED_IDS.update({
    '1611.03631','1807.00412','1908.08031','1912.12294','2001.04420',
    '2005.04755','2103.04909','2105.00636','2109.12674','2203.11934',
    '2204.05575','2208.01582','2210.14222','2211.10581','2305.14018',
    '2306.07962','2308.12570','2310.02601','2311.11722','2311.13081',
    '2311.14100','2403.09900','2403.17933','2408.01841','2408.02061',
    '2409.15634','2409.15783','2504.17838','2505.06923','2506.06664',
    '2506.09042','2508.21065','2511.07292','2511.16372','2511.23369',
    '2601.06474','2604.15308',
})

# Match research subjects, not ordinary words such as "drive" or "in flight".
OUT_OF_SCOPE = re.compile(
    r'\b(?:autonomous (?:driving|vehicles?|cars?|parking)|self[- ]driving(?! networks?\b)|'
    r'(?:end[- ]to[- ]end|high[- ]speed|urban) driving|driving (?:polic(?:y|ies)|world models?|simulators?)|'
    r'aerial (?:robot\w*|manipulat\w*|grasp\w*|navigation|vehicles?|drones?)|'
    r'drones?|uavs?|quadrotors?|quadcopters?|multirotors?|(?:agile|autonomous|high[- ]speed) flight|mavrl|flight control)\b'
    r'|自动驾驶|无人驾驶|无人机|空中(?:机器人|机械臂|操作)', re.I)
GROUND_PLATFORM = re.compile(
    r'\b(?:humanoids?|legged robots?|bipeds?|quadrupeds?|dexterous hands?)\b|人形机器人|足式机器人|灵巧手', re.I)


def outside_scope(title):
    return bool(OUT_OF_SCOPE.search(title) and not GROUND_PLATFORM.search(title))


def excluded(title, aid, section=''):
    return (aid in EXCLUDED_IDS or bool(SECONDARY.search(title)) or outside_scope(title)
            or section=='surveys' or section.endswith('.survey'))


def normalized(title):
    return ''.join(c for c in unicodedata.normalize("NFKC",title).casefold() if c.isalnum())


def identity(p):
    m = AID.search(p['paper'])
    if m:
        return m[1]
    if 'doi.org/' in p['paper']:
        return p['paper'].lower().split('doi.org/')[-1]
    return normalized(p["title"])


def parse(files):
    rows, tables = [], {}
    for num,name in enumerate(FILES,1):
        section = str(num)
        group = num
        for i,line in enumerate(files[name]):
            if line.startswith('#'):
                label = re.sub(r'\[([^\]]+)\]\(.*?\)',r'\1',line.lstrip('# ').strip())
                head = re.match(r'(\d+(?:\.\d+)*)(?:\.| )+(.+)',label)
                if head:
                    section, caption = head.groups()
                    group = int(section[0])
            if not line.startswith('|'):
                continue
            cells = [x.strip() for x in line.strip().strip('|').split('|')]
            if 'Paper' in cells and 'Title' in cells:
                year = cells[0]=='Year'
                key = section
                if key in tables:
                    raise ValueError('Duplicate table '+key)
                tables[key] = (name,i+2,year,caption,group)
            elif '**' in line:
                if len(cells)!=3+int(year):
                    raise ValueError(f'{name}:{i+1} invalid table')
                title,paper,code = cells[-3:]
                paper = next(iter(URL.findall(paper)), '')
                month = re.search(r'20\d\d(?:\.\d\d)?',cells[-2]+' '+cells[0])
                rows.append(dict(title=title.split('**')[1].strip(), paper=paper, github=URL.findall(code),
                                 month=month[0].replace('.','-') if month else '', section=key,
                                 file=name, line=i, stars=title.count('🌟')))
    return tables,rows


def check(p):
    if excluded(p["title"],identity(p),p["section"]):
        raise ValueError("Only primary research may be saved")
    date.fromisoformat(p["date"])
    if not re.fullmatch(r'20\d{2}-(0[1-9]|1[0-2])',p["month"]):
        raise ValueError(p["month"])
    if not normalized(p["title"]) or re.search(r'[|<>\n\r]|\*\*|\]\(',p['title']):
        raise ValueError("Invalid title")
    for url in [p["paper"],*p.get("github",[]),*p.get('projects',[])]:
        if not re.fullmatch(r'https://[^\s|<>\[\]()]+',url) or not urlsplit(url).hostname:
            raise ValueError(url)
    for url in p.get('github',[]):
        if not re.match(r'https://github\.com/[\w.-]+/[\w.-]+',url):
            raise ValueError(url)
    if p['kind'] not in ['New','Cross','Replacement','Publication','Code']:
        raise ValueError(p['kind'])


def merge(files, events):
    tables, rows = parse(files)
    by_id = {identity(r):r for r in rows}
    titles = {normalized(r['title']):r for r in rows}
    additions = {}
    for p in events:
        check(p)
        key = identity(p)
        r = by_id.get(key) or titles.get(normalized(p["title"]))
        if not r:
            if p['kind']=='Code':
                raise ValueError("Unmatched code update "+key)
            r = dict(p, github=list(p.get('github',[])))
            by_id[key] = titles[normalized(r['title'])] = r
            additions.setdefault(p['section'],[]).append(r)
        for link in p.get('github',[]):
            if link.lower() not in [s.lower() for s in r["github"]]:
                r['github'].append(link)
                if 'line' in r:
                    lines = files[r['file']]
                    cells = lines[r['line']].rsplit('|',2)
                    current=cells[1].strip()
                    label='' if current in ('','—','-') else current+'<br>'
                    cells[1] = f' {label}[GitHub]({link}) '
                    lines[r['line']] = '|'.join(cells)
        p['target'] = identity(r)
    for section, records in sorted(additions.items(), key=lambda item: tables[item[0]][1], reverse=True):
        name, pos, year, _, _ = tables[section]
        new = []
        for p in sorted(records,key=lambda p:p['date'],reverse=True):
            refs = [f'[Project]({u})' for u in p.get('projects',[])]
            refs.extend(f'[GitHub]({u})' for u in p['github'])
            links = '<br>'.join(refs) or '—'
            label = 'arXiv' if AID.search(p['paper']) else 'Paper'
            prefix = p['month'][:4]+' | ' if year else ''
            new.append(f"| {prefix}**{p['title']}** | [{label} {p['month'].replace('-','.')}]({p['paper']}) | {links} |")
        files[name][pos:pos] = new


def resolved_rows(files):
    tables,rows = parse(files)
    # Resolve legacy search links or GitHub placeholders when another
    # section already gives the exact same title a stable paper ID.
    canonical = {normalized(r['title']): r for r in rows if AID.search(r['paper'])}
    for row in rows:
        if not AID.search(row['paper']) and normalized(row['title']) in canonical:
            source = canonical[normalized(row['title'])]
            row.update(paper=source['paper'], month=source['month'])
    return tables, rows


def curated(files):
    tables, rows = resolved_rows(files)
    library = {}
    for row in rows:
        key = identity(row)
        item = library.setdefault(key,dict(id=key,title=row['title'],paper=row['paper'],month=row['month'],
                                            github=[],projects=[],sections=[],events={},stars=0))
        item["stars"]=max(item["stars"],row["stars"])
        if row["section"] not in item["sections"]:
            item["sections"].append(row["section"])
        for link in row["github"]:
            if urlsplit(link).hostname != 'github.com':
                if link not in item['projects']:
                    item['projects'].append(link)
            elif link not in item["github"]:
                item["github"].append(link)
    return tables, library


def today():
    return datetime.now(ZoneInfo("Asia/Shanghai")).date()


def recent(day, end):
    return 0 <= (end - date.fromisoformat(day)).days < 7


def read_feed(folder, end):
    for f in sorted(Path(folder).glob('**/*.json')):
        # The 09:00 reports store yesterday's events under the run date.
        if not recent(f.stem,end) and f.stem!=str(end+timedelta(days=1)):
            continue
        for item in json.loads(f.read_text()):
            if recent(item['date'],end):
                yield item


def selection_key(item):
    return paper_key(identity(item))


def paper_key(identifier):
    return hashlib.sha256(identifier.encode()).hexdigest()[:24]


def backfill():
    path=Path('archive/2026-12.json')
    return json.loads(path.read_text()) if path.is_file() else []


def paper_index(rows, tables):
    papers = {}
    for row in sorted(rows,key=lambda r:r["date"]):
        if excluded(row['title'],identity(row),row['section']):
            continue
        # A publisher may advertise an HTTP-only project site. Never expose it
        # or guess that HTTPS works. The required paper URL stays strict.
        projects = row.get('projects', [])
        secure = [url for url in projects if not url.lower().startswith('http://')]
        if len(secure) != len(projects):
            print('Ignoring HTTP project link for', identity(row))
            row = dict(row, projects=secure)
        check(row)
        if row["section"] not in tables:
            raise ValueError("Unknown section "+row["section"])
        key=identity(row)
        item=papers.setdefault(key,dict(id=key,saveKey=selection_key(row),events={},sections=[],github=[],projects=[]))
        for field in ["date","month","paper","title","kind","section"]:
            item[field]=row[field]
        item['basis']=row.get('basis','')
        if row.get('venue'):
            item['venue']=row['venue']
        item['events'][row['date']]=row['kind']
        for field in ['github','projects','sections']:
            for value in ([row['section']] if field=='sections' else row.get(field,[])):
                if value not in item[field]:
                    item[field].append(value)
        item["topic"]=row.get("topic") or (
            "Dex Hand" if row["section"].startswith("2.") else
            "RUA" if row["section"]=="1.8" else
            "Humanoid" if row["section"][0] in "3567" else "Manipulation")
    result=[]
    titles=set()
    for paper in sorted(papers.values(), key=lambda p:p['date'],reverse=True):
        title=normalized(paper['title'])
        if title not in titles:
            titles.add(title)
            result.append(paper)
    return result


def december(end,tables):
    if str(end)<'2026-12-01':
        return []
    rows=[row for row in backfill() if row['date']<=str(end)]
    cutoff=min(str(end),'2026-12-31')
    for path in sorted(Path('daily').glob('**/*.json')):
        if '2026-12-01'<=path.stem<='2027-01-07':
            rows.extend(r for r in json.loads(path.read_text()) if '2026-12-01'<=r['date']<=cutoff)
    return paper_index(rows,tables)


def month_feed(end, tables):
    # December 2026 also has a dedicated archive and permanent deep link.
    if str(end).startswith('2026-12'):
        return december(end,tables)
    start=str(end.replace(day=1))
    rows=[]
    for path in sorted(Path('daily').glob('**/*.json')):
        if start<=path.stem<=str(end+timedelta(days=1)):
            rows.extend(row for row in json.loads(path.read_text()) if start<=row['date']<=str(end))
    return paper_index(rows,tables)


def new_project(row):
    """Legacy activity records and misdated imports can never renew a repository."""
    stamp=row.get('createdAt','')
    if (not isinstance(stamp,str) or not re.fullmatch(r'20\d\d-\d\d-\d\dT\d\d:\d\d:\d\dZ',stamp)
            or row.get('isFork') or row.get('fork') or row.get('isPrivate') or row.get('private')
            or row.get('kind') or type(row.get('stars')) is not int or row['stars']<0
            or not re.fullmatch(r'[a-zA-Z0-9_.-]+/[a-zA-Z0-9_.-]+',row.get('repo',''))
            or row.get('topic') not in ('Humanoid','RUA','Dex Hand','Manipulation')
            or not re.search('[一-鿿]',row.get('summary',''))):
        return False
    created=datetime.fromisoformat(stamp[:-1]+'+00:00').astimezone(ZoneInfo('Asia/Shanghai'))
    return str(created.date())==row.get('date') and not outside_scope(re.sub('[-_]+',' ',row['repo'].split('/')[1]))


def week_end(run_day):
    return run_day-timedelta(days=1)


def weekly(run_day,tables):
    end=week_end(run_day)
    rows=[row for row in backfill() if recent(row['date'],end)]
    papers=paper_index(rows+list(read_feed('daily',end)),tables)
    projects={}
    for row in read_feed('projects',end):
        if not new_project(row):
            continue
        key=row['repo'].casefold()
        # The daily feeds supply individual Chinese descriptions. The scan
        # supplies the latest public metadata even when a report already exists.
        if key not in projects:
            projects[key]=row.copy()
        elif row.get('node'):
            projects[key].update(stars=row['stars'],createdAt=row['createdAt'],date=row['date'])
        else:
            projects[key].update(summary=row['summary'],topic=row['topic'])
    ordered=sorted(projects.values(),key=lambda p:(p['stars'],p['createdAt']),reverse=True)
    return papers,ordered


def move_selection(files, item, destination, source):
    """Move only the chosen membership. Preserve the original Markdown verbatim."""
    if destination in item['sections']:
        return None
    if not source and len(item['sections']) == 1:
        source = item['sections'][0]
    if source not in item['sections']:
        raise ValueError('Select a current category before moving this paper')
    tables, rows = resolved_rows(files)
    if tables[source][2] != tables[destination][2]:
        raise ValueError('Incompatible table columns')
    origin = tables[source][0]
    indices = [r['line'] for r in rows if r['section']==source and identity(r)==item['id']]
    if not indices:
        raise ValueError('Original row not found')
    lines = [files[origin][i] for i in indices]
    for i in reversed(indices):
        del files[origin][i]
    # Removing a row can change the target offset in the same file.
    name, pos, *_ = parse(files)[0][destination]
    files[name][pos:pos] = lines
    updated = curated(files)[1][item['id']]
    expected = (set(item['sections']) - {source}) | {destination}
    if set(updated['sections']) != expected:
        raise ValueError('Failed to move category')
    return dict(updated, section=destination, moved=True)


def selected(files, key, end, destination='', source=''):
    tables,library=curated(files)
    if (destination and destination not in tables) or (source and (not destination or source not in tables)):
        raise ValueError('Unknown category')
    existing=next((r for k,r in library.items() if paper_key(k)==key),None)
    if existing:
        return move_selection(files,existing,destination,source) if destination else None
    papers,_=weekly(end,tables)
    record=next((r for r in papers if r['saveKey']==key),None)
    if not record:
        record=next((r for r in december(end,tables) if r['saveKey']==key),None)
    if not record:
        record=next((r for r in month_feed(week_end(end),tables) if r['saveKey']==key),None)
    if not record:
        raise ValueError("Selection not present in the library or candidate feeds")
    existing=next((r for r in library.values() if normalized(r['title'])==normalized(record['title'])),None)
    if existing:
        return move_selection(files,existing,destination,source) if destination else None
    if record['kind']=='Code' or (source and source!=record['section']):
        raise ValueError("No matching paper or stale source")
    if destination:
        record.update(section=destination,sections=[destination])
    merge(files,[record])
    return record


def save(key, destination='', source=''):
    files={f:Path(f).read_text().splitlines() for f in FILES}
    record=selected(files,key,today(),destination,source)
    if not record:
        return
    folder=Path('selected')
    path=folder/(paper_key(record['id'])+'.json')
    if record.get('moved'):
        # Existing manual entries need no new feed record.
        if path.is_file():
            prior=json.loads(path.read_text())
            prior.update(section=record['section'],sections=record['sections'])
            record=prior
        else:
            record=None
    for name,lines in files.items():
        data='\n'.join(lines)+'\n'
        if data!=Path(name).read_text():
            Path(name).write_text(data)
    if record:
        folder.mkdir(exist_ok=True)
        path.write_text(json.dumps(record,ensure_ascii=False,indent=2)+'\n')


def bookmark_state(library, candidates):
    by_title={normalized(r['title']):r for r in library.values()}
    for r in library.values():
        r.update(saveKey=paper_key(r['id']),included=True)
    for p in candidates:
        saved=library.get(p['id']) or by_title.get(normalized(p['title']))
        p['included']=bool(saved)
        if saved:
            # Retain the feed recommendation in section, filter by actual memberships.
            p.update(saveKey=saved['saveKey'],sections=saved['sections'].copy())


def weekly_markdown(papers,projects,start,end,month):
    def cell(s):
        return s.replace('|','｜').replace('\n',' ').replace('<','&lt;').replace('>','&gt;')
    def links(label,urls):
        return ' · '.join(f'[{label}{i+1 if len(urls)>1 else ""}]({u})' for i,u in enumerate(urls)) or '—'
    def heading(name,count,view,start=start,end=end):
        return [f'# {name}', '', f'{start} 至 {end} · 北京时间 · {count} 条', '',
                f'[网页浏览](https://zihanwang0422.github.io/awesome-loco-manipulation/?view={view}) · [正式清单](README.md)', '']
    for name,entries,header in [
        ('WEEKLY.md',papers,heading('每周 Paper',len(papers),'papers')+['[2026 年 12 月汇总](DECEMBER-2026.md)','']),
        ('DECEMBER-2026.md',month,['# 2026 年 12 月 · 每周 Paper','',
         f'共 {len(month)} 篇候选 · [网页筛选与收藏](https://zihanwang0422.github.io/awesome-loco-manipulation/?view=papers&period=2026-12) · [近七天](WEEKLY.md)','',
         '包含 12 月首发、修订和期刊记录。部分论文的提交或更新早于 12 月，按 [arXiv 公告批次](https://info.arxiv.org/help/availability.html) 归档。DOI 登记日期仅代表索引时间。[回溯范围与来源](TOPICS.md#12-月回溯)',''])]:
        columns=['| 日期 | 方向 | 论文 | 项目 | 代码 |','|---|---|---|---|---|']
        rows=header.copy()
        if name=='WEEKLY.md':
            rows.extend(columns)
        previous=None
        for p in entries:
            if name=='DECEMBER-2026.md':
                day=int(p['date'][-2:]) if p['date'].startswith('2026-12') else 1
                first=1+7*((day-1)//7)
                if first!=previous:
                    rows.extend(['',f'## 12 月 {first} 日至 {min(first+6,31,end.day if str(end).startswith("2026-12") else 31)} 日','',*columns])
                    previous=first
            stamp=(p['date']+' '+p['basis']).strip()
            title=f"[{cell(p['title'])}]({p['paper']})"
            if name=='WEEKLY.md' and (p.get('abstract') or p.get('brief')):
                text=p.get('abstract') or p['brief']
                # Keep external text literal even inside a Markdown table.
                safe=re.sub(r'[&<>|\\\[\]*_`~$!]',lambda m:f'&#{ord(m[0])};',text)
                label='摘要' if p.get('abstract') else '题名导读'
                title+=f'<details><summary>{label}</summary>{safe}</details>'
            rows.append(f"| {stamp} | {cell(p['topic'])} | {title} | {links('Project',p['projects'])} | {links('GitHub',p['github'])} |")
        Path(name).write_text('\n'.join(rows)+'\n')
    rows=heading('每周开源项目',len(projects),'projects')+[
        '仅列出七天内新建的公开非 Fork 仓库，按 Star 数和创建时间降序排列。','',
        '| 创建日期 | 方向 | 仓库 | Stars | 项目介绍 |','|---|---|---|---:|---|']
    for project in projects:
        repo=project['repo']
        rows.append(f"| {project['date']} | {cell(project['topic'])} | [{repo}](https://github.com/{repo}) | {project['stars']} | {cell(project['summary'])} |")
    Path('PROJECTS.md').write_text('\n'.join(rows)+'\n')


def abstract_cache():
    path=Path('abstracts/weekly.json')
    return json.loads(path.read_text()) if path.exists() else {}


def attach_abstracts(papers, cache):
    for p in papers:
        record=cache.get(p['id'],{})
        if record.get('date') != p['date']:
            continue
        if record.get('abstract'):
            zh=translate.render(record)
            if zh:
                p['abstract']=zh
                if zh!=record['abstract']:
                    p['abstractOriginal']=record['abstract']
            else:
                p['awaitingTranslation']=True
        elif record.get('brief'):
            p['brief']=record['brief']


def build():
    files = {f:Path(f).read_text().splitlines() for f in FILES}
    tables,library=curated(files)
    run_day=today()
    end=week_end(run_day)
    start=end-timedelta(days=6)
    papers,projects=weekly(run_day,tables)
    for f in Path('selected').glob('*.json'):
        p=json.loads(f.read_text())
        if p['id'] in library:
            item=library[p['id']]
            item['projects']=list(dict.fromkeys(item['projects']+p['projects']))
    month=december(end,tables)
    current=None if str(end).startswith('2026-12') else month_feed(end,tables)
    january=month_feed(date(2027,1,31),tables) if end>date(2027,1,31) else None
    bookmark_state(library,papers+month+(current or [])+(january or []))
    attach_abstracts(papers,abstract_cache())
    weekly_markdown(papers,projects,start,end,month)
    out=Path("dist")
    shutil.copytree("web",out,dirs_exist_ok=True)
    # GitHub Pages may cache scripts independently of the HTML that uses them.
    page=out/'index.html'
    html=page.read_text()
    for asset in ('app.js','style.css','mark.svg'):
        version=hashlib.sha256((out/asset).read_bytes()).hexdigest()[:16]
        html=html.replace(f'"{asset}"', f'"{asset}?v={version}"')
    page.write_text(html)
    dataset=dict(groups=GROUPS,topics={k:v[-2:] for k,v in tables.items()},items=list(library.values()),
                 papers=papers,december=month,january=january,currentMonth=current,projects=projects,projectEnd=str(end),start=str(start),end=str(end))
    (out/'index.json').write_text(json.dumps(dataset,ensure_ascii=False,separators=(',',':')))
    print(len(library),"curated entries,",len(tables),"tables,",len(papers),"weekly papers,",
          len(month),"December candidates,",len(projects),"weekly repositories")


if __name__=='__main__':
    build()
