"""Discover public robotics repositories and verify dated updates with GitHub GraphQL."""
import tempfile
import concurrent.futures
import hashlib
import json
from pathlib import Path
import re
import subprocess
import time
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

import library

TZ = ZoneInfo('Asia/Shanghai')
# Each group is one GitHub search, with at most five OR operators.
QUERIES = [
    'humanoid OR biped OR 人形机器人 OR 双足',
    'unitree OR 宇树 OR booster-t1 OR booster-k1 OR Fourier-GR1',
    'mjlab OR mimiclab OR robomimiclab OR beyondmimic OR holosoma OR humanoidverse',
    'robocup-humanoid OR toddlerbot OR berkeley-humanoid OR openloong OR roboto_origin OR roboparty',
    '"whole body control" OR "loco manipulation" OR "whole body tracking" OR "motion retargeting" OR "humanoid locomotion"',
    '"dexterous hand" OR dexhand OR "robotic hand" OR 灵巧手 OR "dexterous manipulation" OR "robot hand"',
    'dexterous OR dexhand OR dexhand021 OR dexgrasp OR dexcap OR dexmimic',
    '"in hand manipulation" OR "hand retargeting" OR "hand teleoperation" OR "hand teleop" OR "dex retargeting"',
    '"leap hand" OR "shadow hand" OR "allegro hand" OR "inspire hand" OR "wuji hand" OR "xhand"',
    '"robot use agent" OR "robot use agents" OR "robot-use" OR "agentic manipulation" OR "robot agent" OR "agentic robotics"',
    'RUA OR simpleRUA OR OpenRUA OR RUABench OR "robotic agent" OR "robot harness"',
    '"robot mcp" OR "robotics mcp" OR "robot control agent" OR "embodied agent" OR "robot manipulation agent"',
    '"robot use agent" OR "robot use agents" OR "agentic manipulation" OR "Open-RUA" OR "SimpleRUA" in:readme',
    'dex-retargeting OR dex_retargeting OR dexhand OR dexmimic OR dexgrasp OR dexterous-hand in:readme',
    '"Unitree G1" OR "Unitree H1" OR "Booster T1" OR "Booster K1" OR "Unitree H2" in:readme',
    '"dexterous hand" OR "in-hand manipulation" OR "dexterous manipulation" in:readme',
    '"humanoid robot" OR "bipedal robot" OR "humanoid locomotion" OR "loco-manipulation" in:readme',
    '"robot-use" OR "embodied agent" OR "robotic agent" in:name,description,topics',
    '"robot-use-agent" OR "robot agent" OR "embodied agent" in:readme',
    'dex3 OR dexhand OR dexhand021 OR dexteroushand OR dexforce OR dexhand_ros',
    '"multi fingered hand" OR "prosthetic hand" OR "anthropomorphic hand" OR "tactile hand" OR "bionic hand"',
    '"dexterous grasping" OR "inspire hand" OR "leap hand" OR "shadow hand" OR "allegro hand" in:readme',
    'agibot OR galbot OR "Fourier GR" OR "limx humanoid" OR "booster robotics" OR "kuavo"',
    'openarm OR dexmate OR "humanoid-gym" OR "humanoidverse" OR "g1_description" OR "g1_sdk"',
    'bipedal OR "whole-body humanoid" OR "humanoid teleoperation" OR "humanoid tracking" OR "humanoid manipulation"',
    '"robotic manipulation agent" OR "robot tool use" OR "agentic robot" OR "embodied agents" OR "robot skills" OR "robot agents"',
    '"dexterous manipulation" OR humanoid OR biped OR "robot use agent" OR "dexterous hand" fork:only',
    '"Unitree G1" OR "Unitree H1" OR "robotic hand" OR "dex-retargeting" fork:only',
    'toddlerbot OR "booster robotics" OR "unitree_g1" OR "unitree_h1" OR "Tiangong" in:readme',
]
SEARCH = """query($q:String!,$cursor:String){
 search(query:$q,type:REPOSITORY,first:100,after:$cursor){
 repositoryCount pageInfo{hasNextPage endCursor}
 nodes{... on Repository{id nameWithOwner description createdAt pushedAt isFork isArchived isPrivate
 repositoryTopics(first:15){nodes{topic{name}}} primaryLanguage{name} diskUsage}}
 }}"""

def utc(dt):
    return dt.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def api(query, variables, cache):
    payload = json.dumps(dict(query=query,variables=variables))
    file = cache / (hashlib.sha256(payload.encode()).hexdigest()+'.json')
    if file.exists():
        return json.loads(file.read_text())
    for wait in (2,6,15,35,65,0):
        try:
            result = subprocess.run(['gh','api','graphql','--input','-'], input=payload,
                                    capture_output=True,text=True,timeout=100)
        except subprocess.TimeoutExpired:
            if not wait:
                raise
            time.sleep(wait)
            continue
        try:
            response = json.loads(result.stdout)
        except ValueError:
            response = {}
        if response.get('data') and all(e.get('type')=='NOT_FOUND' for e in response.get('errors',[])):
            file.write_text(json.dumps(response['data'],ensure_ascii=False))
            return response['data']
        err = result.stderr[:220] or str(response.get('errors'))[:220]
        if 'rate limit' in err.lower() and not wait:
            raise ConnectionError('GitHub rate limit exhausted')
        if not wait or 'could not resolve' in err.lower():
            raise RuntimeError(err)
        print('Retrying:',err,flush=True)
        time.sleep(wait)


def discover(term, low, high, cache, field="pushed"):
    fields = '' if ' in:' in term else ' in:name,description,topics'
    q = f'{term}{fields} {field}:{utc(low)}..{utc(high)} is:public'
    cursor = None
    found = {}
    while True:
        result = api(SEARCH,dict(q=q,cursor=cursor),cache)['search']
        if result['repositoryCount']>1000:
            if low>=high:
                raise ValueError('Search overflow: '+q)
            mid=low+timedelta(seconds=int((high-low).total_seconds())//2)
            return discover(term,low,mid,cache,field) | discover(term,mid+timedelta(seconds=1),high,cache,field)
        for repo in result['nodes']:
            if repo and not repo['isPrivate'] and not repo['isArchived']:
                found[repo['id']]=repo
        if not result['pageInfo']['hasNextPage']:
            break
        cursor=result['pageInfo']['endCursor']
    return found


def run_search(terms,low,high,cache):
    result={}
    def query(pair):
        i,term=pair
        found=discover(term,low,high,cache)
        print(i,term[:30],len(found),flush=True)
        if ' in:readme' not in term and 'fork:only' not in term:
            found.update(discover(term,low,high,cache,'created'))
        return found
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        for found in pool.map(query,enumerate(terms)):
            result.update(found)
    return result

DETAIL = """query($ids:[ID!]!,$since:GitTimestamp!,$until:GitTimestamp!){
 nodes(ids:$ids){... on Repository{
 id nameWithOwner isPrivate licenseInfo{spdxId}
 releases(first:100,orderBy:{field:CREATED_AT,direction:DESC}){
 nodes{publishedAt url name tagName isDraft}}
 defaultBranchRef{name target{... on Commit{
 tree{entries{name type}}
 history(first:40,since:$since,until:$until){pageInfo{hasNextPage endCursor} nodes{oid committedDate messageHeadline}}
 }}}
 }}
}"""
README = """query($ids:[ID!]!){nodes(ids:$ids){... on Repository{
 id object(expression:"HEAD:README.md"){... on Blob{text}}}}}"""


def chunks(items, n):
    for i in range(0,len(items),n):
        yield items[i:i+n]


def batches(query,ids,variables,cache,n=25):
    def fetch(part):
        try:
            return [r for r in api(query,dict(variables,ids=part),cache)['nodes'] if r]
        except (RuntimeError,subprocess.TimeoutExpired):
            if len(part)>1:
                half=len(part)//2
                return fetch(part[:half])+fetch(part[half:])
            raise
    with concurrent.futures.ThreadPoolExecutor(max_workers=4) as pool:
        for records in pool.map(fetch,chunks(list(ids),n)):
            yield from records

def watchlist():
    """Previously tracked projects and repositories linked in the curated topics."""
    _,papers=library.curated({f:Path(f).read_text().splitlines() for f in library.FILES})
    tracked={}
    for paper in papers.values():
        for key in paper['sections']:
            topic = ('RUA' if key=='1.8' else 'Dex Hand' if key.startswith('2.') else
                     'Humanoid' if key.startswith('6.') else None)
            if topic:
                for url in paper['github']:
                    m=re.match(r'https://github.com/([\w.-]+/[\w.-]+)',url)
                    if m: tracked[m[1].removesuffix('.git').lower()]=topic
    for f in sorted(Path('projects').rglob('*.json')):
        if f.parent.name=='scan':
            continue
        for row in json.loads(f.read_text()):
            if row['topic'] in ('RUA','Dex Hand','Humanoid'):
                tracked.setdefault(row['repo'].lower(),row['topic'])
    return tracked


def lookup(tracked,cache):
    fields=SEARCH.split('... on Repository{')[1].split('diskUsage')[0]+'diskUsage'
    def group(names):
        entries=[]
        for i,name in enumerate(names):
            owner,repo=name.split('/')
            entries.append(f'r{i}: repository(owner:{json.dumps(owner)},name:{json.dumps(repo)}){{{fields}}}')
        return api('query{'+ ' '.join(entries)+'}',{},cache).values()
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        return {r['id']:r for part in pool.map(group,chunks(sorted(tracked),35)) for r in part
                if r and not r['isPrivate'] and not r['isArchived']}

INDEX = re.compile(r'awesome|paper.?list|paper.?daily|daily.?arxiv|arxiv.?daily|daily.?paper|arxiv.?paper|[.]github[.]io$|readings?[-_]?list|papers.with.code|starred[-_]?repos|github[-_]?trending|research[-_]?digest|机器人日报',re.I)
NON_PROJECT = re.compile(r'\b(?:curated (?:list|collection)|list of papers|daily papers|paper collection|paper list|resource list|literature review|weekly newsletter|trending repos|job board)\b|论文合集|论文汇总|论文列表|精选论文|每日论文',re.I)
HUM = re.compile(r'\b(?:humanoids?|biped(?:al|s)?|loco ?manipulation|unitree (?:g1|h[12]|r1)|g1 (?:sim|robot|deploy|isaac|locomotion|mujoco|description)|booster (?:k1|t1|robotics)|toddlerbot|roboparty|openloong|kuavo|roboto origin|supermimic|beyondmimic|humanoidverse|holosoma|tiangong (?:robot|humanoid)|adam lite|fourier gr[12])\b|人形机器人|双足机器人|人形機器人|双足行走',re.I)
DEX = re.compile(r'\b(?:dexterous (?:hand\w*|manipulat\w*|grasp\w*|teleop\w*|robot\w*)|dexhand\w*|dex(?:grasp|mimic|retarget|cap|3|teroushand)\w*|dex retarget\w*|in hand (?:manipulation|rotation|reorientation)|(?:robotic|robot|anthropomorphic|bionic|prosthetic|multi ?finger(?:ed)?|allegro|shadow|leap|inspire|wuji|tactile|dex|schunk|unitree) hands?|hand (?:retarget\w*|teleop\w*)|xhand|handumi|wuji (?:sdk|mjlab|isaaclab)|schunk svh|dex3 1)\b|灵巧手|机械手指|多指手|五指机械手|手内操作',re.I)
RUA = re.compile(r'\b(?:robot use (?:agents?|agentic|benchmark\w*)|agentic (?:robot\w*|manipulation|embodied|control of robots?)|robot(?:ics?|ic)? (?:use |control |manipulation )?agents?|robot(?:ics?|ic)? (?:harness|mcp)|code as (?:polic\w*|actions?)|(?:simple|live|fast|open|streaming|turbo|py|sky)?rua(?:bench|infer|lab)?|mcp (?:for )?robot\w*)\b|机器人智能体|具身智能体',re.I)
ROBOT = re.compile(r'\b(?:robot\w*|manipulat\w*|lerobot|mujoco|sim2real|embodied|isaac ?lab|realman|libero|robosuite|franka|so101|so 101|gripper\w*)\b|机器人|机械臂|具身',re.I)
IRRELEVANT = re.compile(r'\b(?:vrchat|minecraft|roblox|metahuman|vtuber|vroid|mixamo avatar|second life|fortnite|gmod|avatar rig|character rig|npc|game character|character animation|furry|skyrim|godot game|roblox game|unreal engine game|discord bot|trading bot|rag chatbot|self driving car|quadcopter|quadrotor|drones?|uav)\b|游戏角色|自动驾驶|无人机|虚拟主播',re.I)
NO_CODE = re.compile(r'^(?:(?:translate|bring|polish|refresh|clean up|adjust|revise|rework|write|add|update|fix|prepare|improve|sync|correct) .{0,26}(?:readmes?\b|documentation\b|\blicen[cs]e$|typos?\b|social preview|official ai app icons)|add (?:gitignore|news)|configure github pages|journal:|walking gif|update project page|add demo video|update demo video|show the full drone|daily digest|add .{0,12}articles|update tracker database|update paper figures|trim the paper|chore: daily|docs?(?:\b|:)|(?:update|create|add|fix|edit|delete|modify|upload|improve|change|revise|rename|chore: update) (?:the )?(?:readme|docs?\b|license|website|changelog|documentation|citation|links?|paper list|images?|video|badges?|logo|banner|typos?|[.]gitignore)|(?:merge (?:pull request|branch|remote)|bump |dependabot|chore\(deps\)|pages build|auto.?update|initial plan|wip: docs))|^.{0,50}\.(?:md|rst|png|jpg|gif|svg|mp4|html)$|更新自述|更新文档|更新说明|修改文档',re.I)
ASSET = re.compile(r'\.(?:py|cpp|cc|c|h|hpp|rs|js|tsx?|ino|urdf|xml|xacro|ipynb|onnx|pt|stl|sldprt|step|yaml|launch|sh|toml|cu|m|go|so|whl|safetensors|zip|mjcf|parquet|hdf5)$',re.I)
SOURCE_DIR = re.compile(r'^(?:src|tests?|tools|scripts?|examples?|data(?:sets?)?|policy|policies|meshes|models?|code|urdf|ros2?|robots?|packages?|hardware|software|firmware|python|sim|simulation|deploy|train|control|controllers?|learning|sdk|assets|configs?|configurations?|weights?|checkpoints?|cad|envs|lib|applications?|modules?|launch|isaaclab|tasks?|resources?|mjcf|drivers?)(?:$|[_-])',re.I)


def clean(text):
    return re.sub(r'\s+',' ',re.sub('[^a-zA-Z0-9\u4e00-\u9fff]+',' ',text)).strip()


def metadata(repo):
    return clean(' '.join([repo['nameWithOwner'],repo['description'] or '',
                      *[n['topic']['name'] for n in repo['repositoryTopics']['nodes']]]))


def eligible(repo):
    return (not (repo['isPrivate'] or repo['isArchived']) and repo['diskUsage']
            and not INDEX.search(repo['nameWithOwner']) and not NON_PROJECT.search(repo['description'] or ''))


def target(d):
    return ((d.get('defaultBranchRef') or {}).get('target') or {})


def files(d):
    return [r['name'] for r in target(d).get('tree',{}).get('entries') or []]


def basic(repo,d):
    names=files(d)
    if not eligible(repo) or not names or d['isPrivate']:
        return False
    return (any(ASSET.search(f) or SOURCE_DIR.search(f) for f in names)
            or any('.' not in f and f.lower() not in ('docs','media','figures','images','videos','license','website','doc','static','public','img','imgs','figs','papers','results','assets') for f in names))


def classify(repo,d,readme,known):
    name=repo['nameWithOwner'].lower()
    main=metadata(repo)
    if IRRELEVANT.search(main) and not re.search(r'humanoid robot|robotic hand|robot use agent',main,re.I):
        return None
    if name in known:
        return known[name]
    intro=clean(re.sub(r'https?://\S+',' ',readme[:4500]))
    if NON_PROJECT.search(intro[:400]):
        return None
    roots=clean(' '.join(files(d)))
    direct=main+' '+roots
    text=direct+' '+intro
    for subject in (direct,text):
        if DEX.search(subject): return 'Dex Hand'
        if RUA.search(subject) and ROBOT.search(text): return 'RUA'
        if HUM.search(subject): return 'Humanoid'
        if re.search(r'\bembodied agents?\b',subject,re.I) and re.search(r'\b(?:manipulation|real robot|robot arms?|robot control|robot learning|robotics?|grasping)\b',text,re.I):
            return 'RUA'
    return None

def day(timestamp):
    return datetime.fromisoformat(timestamp.replace('Z','+00:00')).astimezone(TZ).date().isoformat()


def aliases(fields,cache,n=24,workers=3):
    """Send small independent GraphQL selections in one request, isolating failures."""
    def fetch(group):
        query='query{'+ ' '.join(f'q{i}: {expr}' for i,(_,expr) in enumerate(group))+'}'
        try:
            data=api(query,{},cache)
            return {key:data.get(f'q{i}') for i,(key,_) in enumerate(group)}
        except (RuntimeError,subprocess.TimeoutExpired):
            if len(group)==1:
                raise
            mid=len(group)//2
            return fetch(group[:mid]) | fetch(group[mid:])
    with concurrent.futures.ThreadPoolExecutor(max_workers=workers) as pool:
        for result in pool.map(fetch,chunks(list(fields.items()),n)):
            yield from result.items()


def node(repo_id,expr):
    return f'node(id:{json.dumps(repo_id)}){{...on Repository{{{expr}}}}}'


def histories(details,low,high,cache):
    pending={k:target(d)['history']['pageInfo'] for k,d in details.items() if target(d)}
    while pending:
        queries={}
        for k,info in pending.items():
            if info['hasNextPage']:
                args=f'since:"{utc(low)}",until:"{utc(high)}",first:100,after:{json.dumps(info["endCursor"])}'
                queries[k]=node(k,'defaultBranchRef{target{... on Commit{history('+args+'){pageInfo{hasNextPage endCursor} nodes{oid committedDate messageHeadline}}}}}')
        pending={}
        for k,item in aliases(queries,cache,12):
            history=target(item or {}).get('history')
            if not history:
                raise RuntimeError('No history for '+k)
            previous=target(details[k])['history']
            previous['nodes'].extend(history['nodes'])
            previous['pageInfo']=pending[k]=history['pageInfo']


def independent(details,cache):
    fields={}
    for k,d in details.items():
        branch=d['nameWithOwner'].split('/')[0]+':'+d['defaultBranchRef']['name']
        fields[k]=node(k,'parent{defaultBranchRef{compare(headRef:'+json.dumps(branch)+'){commits(last:100){nodes{oid}}}}}')
    for k,row in aliases(fields,cache,12):
        parent=(row or {}).get('parent') or {}
        diff=(parent.get('defaultBranchRef') or {}).get('compare') or {}
        own={c['oid'] for c in diff.get('commits',{}).get('nodes',[])}
        history=target(details[k])['history']
        history['nodes']=[c for c in history['nodes'] if c['oid'] in own]


def changed_files(pairs,cache):
    queries={}
    tree='tree{entries{name oid}}'
    for k,sha in pairs:
        queries[k,sha]=node(k,'object(oid:"'+sha+'"){... on Commit{'+tree+' parents(first:1){nodes{'+tree+'}}}}')
    for key,item in aliases(queries,cache,30):
        commit=(item or {}).get('object')
        if not commit:
            yield key,[]
            continue
        def paths(obj):
            return {i['name']:i['oid'] for i in obj['tree']['entries'] or []}
        parents=commit['parents']['nodes']
        prior=paths(parents[0]) if parents else {}
        current=paths(commit)
        yield key,sorted(p for p in current if current[p]!=prior.get(p))


def by_day(d,low,high):
    calendar={}
    for c in target(d)['history']['nodes']:
        stamp=c['committedDate']
        if utc(low)<=stamp<=utc(high) and not NO_CODE.search(c['messageHeadline']):
            calendar.setdefault(day(stamp),[]).append(c)
    return calendar

NOISE = re.compile(r'\b(?:paper(?:s|s? (?:reading|search|digest|weekly|monitor|hub|garden|agent|radar|data|aggregator))|newsletter|blogs?|leaderboards?|portfolio|homepages?|project page|project website|personal website|personal skills|agent marketplace|daily news|arxiv|research daily|academic writing|learning notes|research notes|hackathon prep|price index|stock market|trending|commercial registry|filing anchored|public register of|research hub|market intelligence|company directory|robot directory|robotics directory|robotics index|daily radar|enterprise news|news platform|news aggregator|markdown notes|newsletter|product brochures|personal site|tracking database|static site|website for|website of|3d game|strategy game|arcade game|endless runner|stock research|job board|game assets?|game engine|astrbot|godot|cyberpunk|ragdoll|iron man|meme coin|etfs?|space station|iss|satellites?|blockchain|robot stocks?|price comparison|blender addon|blender plugin|ai girlfriend|roleplay|role play|satellite tracker|spacecraft|3d portfolio|virtual reality game|anime|movie|sci fi|unity game|metaverse|horror game|ai news|minecraft|avatars?|vrm|motion graphics|trading|cryptocurrency|discord|tokenomics|interview prep|robot prices?|job listings|survey of|notes on)\b|学习笔记|追踪数据|知识库|全网工作汇总|论文与博客|拟人|角色扮演|游戏引擎|日报|论文阅读|周报|论文追踪|学术主页|个人主页|量化交易',re.I)
TECH = re.compile(r'\b(?:mujoco|mjx|mjlab|isaac\w*|ros2?|ros 2|biped\w*|reinforcement learning|imitation learning|sim2real|retarget\w*|simulat\w*|robot learning|robot arms?|dexterous|humanoid robots?|kinematics|locomotion|controller|fw|hardware|servo\w*|firmware|grasp\w*|teleop\w*|manipulation|actuator\w*|robot control|unitree|g1|leap hand|h1|robotics?|urdf|motors?|motion tracking|embodied ai|ppo|walking|vla|robocup|mimic|embodiment|libero|gymnasium|hardware|physical ai|robot platforms?)\b|机器人|机械臂|灵巧|运动控制|仿真|遥操作|人形|执行器',re.I)
SKIP_PATH=re.compile(r'^(?:[.]|logs?$|news$|posts$|blog$|articles$|abstract$|readme|docs?$|documentation|changelog|changes[.]|citation|credits|authors|license|contributing|code.of.conduct|security[.]|web(?:site)?$|static$|site$|images?$|figs?$|figures?$|photos?$|videos?$|media$|screenshots?$|gifs?$|badges?$|papers?$|examples?[.]md|public$|dist$|build$|node_modules$|__pycache__|package-lock[.]|yarn[.]lock|uv[.]lock)|[.](?:md|mdx|rst|html?|txt|jpg|jpeg|gif|png|webp|svg|mp4|mov|ico|css|pdf|pptx?|docx?|log|drawio|lock|bib)$',re.I)
GENERIC = re.compile(r'^(?:(?:initial|first|new) commit|add files via upload|upload files|updates?|fix|commit|submit|init|wip|changes?|test|上传|更新|提交|[\W\d]+)[ .!]*$',re.I)


# Reviewed collisions: robot references in unrelated showcases, market feeds,
# general coursework and tools using a different meaning of the search term.
UNRELATED = set('''
mcyy23633/ai-research sayoood/tanitsim 2230047798-byte/eihk-platform
dillonjohnson7/knapsack jessiesalas/open-campus-3d nosai-federation/community
soroshf/llm-council allenabraham106/3d-reconstruction-by-iphone
avikds/kaggle-notebooks-avik hiquastar/ai-course hitendharpure/hiten-dharpure
inematds/cardshorts linnoff88-dev/arckhe-cardshorts martin2025/elon-report-extension
maxyang0624/ricochet-robots-rl notpravi25/yt_tech_recommendation
operationgenetics/arbitrum-one-antartica-ice-glacier-saver peterxing/clovernook-farm
rahularulbalan-011105/landingpage zjx-patrick/embodied-agent-interviewer
wenan4/embodied-ai-market-reaction mohamed-saied-1/omnistock
mahtabjk123-afk/bolmizan-digital-khata ahmed122223-g/ai-project
'''.split())


def relevant(repo,d,doc,known):
    if not basic(repo,d):
        return None
    name=repo['nameWithOwner'].lower()
    if name in UNRELATED or name.split('/')[0]==name.split('/')[1] or re.search(r'(?:/website$|/daily-|[-_]radar$|[-_]site$|/\.github$|[-_]project[-_]page$|/listedfacts$|[-_]product[-_]docs$|[-_]robotics[-_]tracker$|/bestofrobots$|/sciencegym$|/tsubuyai-tech$|/enganim$|/blender_lattice$|/ai-voice-bot_v1$|[-_.]daily$|robot[s-]*monitor$|price-index|intelligence-dashboard|research-hub|physical-ai-dashboard|robotics-intelligence$|robotetfs|news-digest|embodied-textbook|[.]com$)',name):
        return None
    topic=classify(repo,d,doc,known)
    if not topic:
        return None
    if NOISE.search(clean(name.split('/')[1])) or NOISE.search(clean((repo['description'] or '')[:145])):
        return None
    if name in known:
        return topic
    roots=files(d)
    title=metadata(repo)
    intro=clean(re.sub(r'https?://\S+',' ',doc[:3000]))
    body=title+' '+intro
    if NOISE.search(intro[:300]) or IRRELEVANT.search(title+' '+intro[:200]):
        return None
    language=(repo['primaryLanguage'] or {}).get('name','')
    if language in ('HTML','CSS','SCSS','MDX','TeX','Astro','Markdown') and not any(ASSET.search(f) and not f.endswith(('.js','.ts')) for f in roots):
        return None
    if not (re.search(r'robot|robotics|arm control|机器人|机械臂|人形机|灵巧手|双足|机械手|仿真|机械指|biped|dexterous|urdf|unitree|mujoco|servo|isaac|prosthe|bionic|locomot|teleop|motion retarget|sim2real|ros2|actuator|motor control|wuji|schunk|hand manipulat|roboparty|kinematics|dynamixel|reachy|g1 (?:sim|sdk)|booster t1|booster k1|embodied ai|胳膊',body+' '+clean(' '.join(roots)),re.I)):
        return None
    if not (TECH.search(body) or any(SOURCE_DIR.search(f) for f in roots)):
        return None
    if topic=='Humanoid' and not re.search(r'humanoid|biped|g1|h1|h2|双足|人形|roboparty|toddlerbot|loco ?manipulation|roboto origin|booster|kuavo|supermimic|holosoma|beyondmimic|openloong',body+' '+clean(' '.join(roots)),re.I):
        return None
    if topic=='RUA' and not (ROBOT.search(body) and re.search(r'robot use|robotic|robot control|robot agent|manipulat|embodied|mujoco|机器人|机械臂|isaac|franka|lerobot|physical ai|libero|grasp|vla',body,re.I)):
        return None
    return topic


def safe_text(value,limit):
    value=re.sub(r'https?://\S+|[\x00-\x1f<>\[\]`|*\\]|@[\w.-]+',' ',value)
    value=' '.join(value.split())
    value=re.sub(r'(?i)\b(?:gh[pousr]_|github_pat_|sk-)[a-z0-9_-]{12,}', '[redacted]',value)
    return value[:limit-1]+'…' if len(value)>limit else value


def evidence_row(d,topic,timestamp,kind,summary,source):
    return dict(repo=d['nameWithOwner'],topic=topic,date=day(timestamp),
                time=datetime.fromisoformat(timestamp.replace('Z','+00:00')).astimezone(TZ).strftime('%H:%M'),
                kind=kind,summary=summary,evidence=[source],resources=[],scan=True)


def events(repo,d,topic,low,high,changes):
    for release in d['releases']['nodes']:
        when=release.get('publishedAt')
        if not when or not utc(low)<=when<=utc(high) or release['isDraft']:
            continue
        assets=[a['name'] for a in release.get('releaseAssets',{}).get('nodes',[]) if ASSET.search(a['name'])]
        if not assets and not any(ASSET.search(f) or SOURCE_DIR.search(f) for f in files(d)):
            continue
        summary='发布 '+safe_text(release['name'] or release['tagName'],90)
        if assets:
            summary+=' · '+safe_text('、'.join(assets),80)
        yield evidence_row(d,topic,when,'版本发布',summary,release['url'])
    for on,commits in by_day(d,low,high).items():
        for c in commits:
            sha=c['oid']
            changed=changes.get(sha,[])
            paths=[p for p in changed if not SKIP_PATH.search(p)]
            if not paths:
                continue
            if library.outside_scope(c['messageHeadline']):
                continue
            message=safe_text(c['messageHeadline'],100)
            if GENERIC.fullmatch(message) or len(message)<5:
                info=safe_text(repo.get('description') or '',70)
                message=(info+' · ' if info else '')+'更新 '+safe_text('、'.join(paths[:4]),92)
            else:
                message+=' · '+safe_text('、'.join(paths[:3]),58)
            kind='新仓库提交' if day(repo['createdAt'])==on else '代码更新'
            if repo['isFork']:
                kind='Fork 独立更新'
            yield evidence_row(d,topic,c['committedDate'],kind,message,'https://github.com/'+d['nameWithOwner']+'/commit/'+sha)
            break


def save_rows(rows,low,high):
    folder=Path('projects/scan')
    folder.mkdir(parents=True,exist_ok=True)
    days={str(low.date()+timedelta(days=i)):[] for i in range((high.date()-low.date()).days+1)}
    for row in rows:
        days[row['date']].append(row)
    for on,items in days.items():
        p=folder/(on+'.json')
        prior=json.loads(p.read_text()) if p.exists() else []
        merged={}
        for item in prior+items:
            key=(item['repo'].lower(),item['evidence'][0] if item['kind']=='版本发布' else 'commit')
            if key not in merged or item['time']>=merged[key]['time']:
                merged[key]=item
        ordered=sorted(merged.values(),key=lambda r:(r['time'],r['repo'].lower()),reverse=True)
        if ordered!=prior:
            p.write_text(json.dumps(ordered,indent=2,ensure_ascii=False)+'\n')


def window(now):
    midnight=now.astimezone(TZ).replace(hour=0,minute=0,second=0,microsecond=0)
    return midnight-timedelta(days=7),midnight-timedelta(seconds=1)


def scan(now,cache):
    low,high=window(now)
    # Pushed is the latest push, so include today's pushes in discovery, but
    # never in yesterday's evidence. Revisit two discovery days for indexing lag.
    latest=high+timedelta(seconds=1)
    repos=run_search(QUERIES,latest-timedelta(days=2),now,cache)
    tracked=watchlist()
    # Include releases without a fresh push on known repositories.
    repos.update(lookup(tracked,cache))
    ids=[k for k,r in repos.items() if eligible(r)]
    print('Public candidates:',len(ids),flush=True)
    dates=dict(since=utc(low),until=utc(high))
    details={d['id']:d for d in batches(DETAIL,ids,dates,cache) if basic(repos[d['id']],d)}
    active=[k for k,d in details.items() if target(d)['history']['nodes'] or
            any(utc(low)<=(r['publishedAt'] or '')<=utc(high) for r in d['releases']['nodes'])]
    docs={r['id']:((r.get('object') or {}).get('text') or '')[:6000] for r in
          batches(README,[k for k in active if repos[k]['nameWithOwner'].lower() not in tracked],{},cache)}
    topics={k:relevant(repos[k],details[k],docs.get(k,''),tracked) for k in active}
    selected={k:details[k] for k,t in topics.items() if t}
    print('Matching repositories:',len(selected),flush=True)
    histories(selected,low,high,cache)
    independent({k:d for k,d in selected.items() if repos[k]['isFork']},cache)
    # Seek the most recent code-bearing commit per repository and local day.
    changes={}
    pending=[(k,cs) for k,d in selected.items() for cs in by_day(d,low,high).values()]
    while pending:
        # Batch fallback commits too, to avoid a network round trip per
        # documentation-only commit in a high-activity repository.
        width=1 if len(pending)>80 else 10
        pairs={(k,c['oid']) for k,cs in pending for c in cs[:width] if c['oid'] not in changes}
        for (_,sha),paths in changed_files(sorted(pairs),cache):
            changes[sha]=paths
        pending=[(k,cs[width:]) for k,cs in pending if len(cs)>width and not any(
            not SKIP_PATH.search(p) and not library.outside_scope(c['messageHeadline'])
            for c in cs[:width] for p in changes[c['oid']])]
    rows=[e for k,d in selected.items() for e in events(repos[k],d,topics[k],low,high,changes)]
    print('Verified events:',len(rows),'across',len({p['repo'] for p in rows}),'repositories')
    if not rows:
        raise RuntimeError('No events across all sources. Retain the last successful snapshot.')
    save_rows(rows,low,high)


if __name__=='__main__':
    with tempfile.TemporaryDirectory() as folder:
        scan(datetime.now(TZ),Path(folder))
