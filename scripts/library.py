"""Merge verified daily records into the existing tables and generate a static index."""
import json, re, shutil, unicodedata
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

FILES = ['manipulation.md','dexterous_manipulation.md','locomotion.md','README.md']
GROUPS = ['Manipulation','Dexterous Hand','Locomotion','Mobile Manipulation','Legged Loco-Manipulation',
          'Whole-Body Control','Motion Synthesis','Surveys']
AID = re.compile(r'(?:arxiv|alphaxiv)\.org/(?:abs|pdf)/(\d{4}\.\d{4,5})',re.I)
URL = re.compile(r'\]\((https?://[^)\s]+)\)')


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
                elif label=='Surveys' and line.startswith('## '):
                    section, caption, group = 'surveys','Surveys',8
                sub = label=='Surveys'
            if not line.startswith('|'):
                continue
            cells = [x.strip() for x in line.strip().strip('|').split('|')]
            if 'Paper' in cells and 'Title' in cells:
                year = cells[0]=='Year'
                key = section + ('.survey' if not year or (sub and group==2) else '')
                topic = caption + (' · Surveys' if key.endswith('.survey') else '')
                if key in tables:
                    raise ValueError('Duplicate table '+key)
                tables[key] = (name,i+2,year,topic,group)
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
                    cells[1] = ' '+'<br>'.join(f'[GitHub]({x})' for x in r["github"])+' '
                    lines[r['line']] = '|'.join(cells)
        p['target'] = identity(r)
    for section, records in sorted(additions.items(), key=lambda item: tables[item[0]][1], reverse=True):
        name, pos, year, _, _ = tables[section]
        new = []
        for p in sorted(records,key=lambda p:p['date'],reverse=True):
            links = '<br>'.join(f'[GitHub]({u})' for u in p['github']) or '—'
            label = 'arXiv' if AID.search(p['paper']) else 'Paper'
            prefix = p['month'][:4]+' | ' if year else ''
            new.append(f"| {prefix}**{p['title']}** | [{label} {p['month'].replace('-','.')}]({p['paper']}) | {links} |")
        files[name][pos:pos] = new


def build():
    files = {f:Path(f).read_text().splitlines() for f in FILES}
    events = [p for f in sorted(Path('daily').glob('**/*.json')) for p in json.loads(f.read_text())]
    merge(files,events)
    tables,rows = parse(files)
    # Resolve legacy search links or GitHub placeholders when another
    # section already gives the exact same title a stable paper ID.
    canonical = {normalized(r['title']): r for r in rows if AID.search(r['paper'])}
    library = {}
    for row in rows:
        if not AID.search(row['paper']) and normalized(row['title']) in canonical:
            source = canonical[normalized(row['title'])]
            row.update(paper=source['paper'], month=source['month'])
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
    for p in events:
        target = p["target"]
        if target not in library:
            target = identity(canonical[normalized(p['title'])])
        item = library[target]
        item["events"][p["date"]] = p["kind"]
        if not item["paper"] or '/search?' in item["paper"]:
            item["paper"]=p["paper"]
        for url in p.get("projects",[]):
            if url not in item["projects"]:
                item["projects"].append(url)
    for name,lines in files.items():
        data = '\n'.join(lines)+'\n'
        if data!=Path(name).read_text():
            Path(name).write_text(data)
    out=Path("dist")
    shutil.copytree("web",out,dirs_exist_ok=True)
    dataset=dict(groups=GROUPS,topics={k:v[-2:] for k,v in tables.items()},items=list(library.values()))
    (out/'index.json').write_text(json.dumps(dataset,ensure_ascii=False,separators=(',',':')))
    print(len(rows),"rows,",len(library),"unique entries,",len(tables),"tables,",len(events),"events")


if __name__=='__main__':
    build()
