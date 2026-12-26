"""Find newly created public robotics repositories by GitHub creation date."""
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
    'toddlerbot OR "booster robotics" OR "unitree_g1" OR "unitree_h1" OR "Tiangong" in:readme',
]
SEARCH = """query($q:String!,$cursor:String){
 search(query:$q,type:REPOSITORY,first:100,after:$cursor){
 repositoryCount pageInfo{hasNextPage endCursor}
 nodes{... on Repository{id nameWithOwner description createdAt stargazerCount isFork isArchived isPrivate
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


def discover(term, low, high, cache):
    fields = '' if ' in:' in term else ' in:name,description,topics'
    q = f'{term}{fields} created:{utc(low)}..{utc(high)} is:public'
    cursor = None
    found = {}
    while True:
        result = api(SEARCH,dict(q=q,cursor=cursor),cache)['search']
        if result['repositoryCount']>1000:
            if low>=high:
                raise ValueError('Search overflow: '+q)
            mid=low+timedelta(seconds=int((high-low).total_seconds())//2)
            return discover(term,low,mid,cache) | discover(term,mid+timedelta(seconds=1),high,cache)
        for repo in result['nodes']:
            if repo and is_new(repo,low,high):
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
        return found
    with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
        for found in pool.map(query,enumerate(terms)):
            result.update(found)
    return result

DETAIL = """query($ids:[ID!]!){nodes(ids:$ids){... on Repository{
 id nameWithOwner createdAt stargazerCount isPrivate isArchived isFork
 defaultBranchRef{target{... on Commit{tree{entries{name type}}}}}
 object(expression:"HEAD:README.md"){... on Blob{text}}
 }}}"""


def is_new(repo,low,high):
    return (not (repo['isPrivate'] or repo['isArchived'] or repo['isFork'])
            and utc(low)<=repo['createdAt']<=utc(high))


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


INDEX = re.compile(r'awesome|paper.?list|paper.?daily|daily.?arxiv|arxiv.?daily|daily.?paper|arxiv.?paper|[.]github[.]io$|readings?[-_]?list|papers.with.code|starred[-_]?repos|github[-_]?trending|research[-_]?digest|机器人日报',re.I)
NON_PROJECT = re.compile(r'\b(?:curated (?:list|collection)|list of papers|daily papers|paper collection|paper list|resource list|literature review|weekly newsletter|trending repos|job board)\b|论文合集|论文汇总|论文列表|精选论文|每日论文',re.I)
HUM = re.compile(r'\b(?:humanoids?|biped(?:al|s)?|loco ?manipulation|unitree (?:g1|h[12]|r1)|g1 (?:sim|robot|deploy|isaac|locomotion|mujoco|description)|booster (?:k1|t1|robotics)|toddlerbot|roboparty|openloong|kuavo|roboto origin|supermimic|beyondmimic|humanoidverse|holosoma|tiangong (?:robot|humanoid)|adam lite|fourier gr[12])\b|人形机器人|双足机器人|人形機器人|双足行走',re.I)
DEX = re.compile(r'\b(?:dexterous (?:hand\w*|manipulat\w*|grasp\w*|teleop\w*|robot\w*)|dexhand\w*|dex(?:grasp|mimic|retarget|cap|3|teroushand)\w*|dex retarget\w*|in hand (?:manipulation|rotation|reorientation)|(?:robotic|robot|anthropomorphic|bionic|prosthetic|multi ?finger(?:ed)?|allegro|shadow|leap|inspire|wuji|tactile|dex|schunk|unitree) hands?|hand (?:retarget\w*|teleop\w*)|xhand|handumi|wuji (?:sdk|mjlab|isaaclab)|schunk svh|dex3 1)\b|灵巧手|机械手指|多指手|五指机械手|手内操作',re.I)
RUA = re.compile(r'\b(?:robot use (?:agents?|agentic|benchmark\w*)|agentic (?:robot\w*|manipulation|embodied|control of robots?)|robot(?:ics?|ic)? (?:use |control |manipulation )?agents?|robot(?:ics?|ic)? (?:harness|mcp)|code as (?:polic\w*|actions?)|(?:simple|live|fast|open|streaming|turbo|py|sky)?rua(?:bench|infer|lab)?|mcp (?:for )?robot\w*)\b|机器人智能体|具身智能体',re.I)
ROBOT = re.compile(r'\b(?:robot\w*|manipulat\w*|lerobot|mujoco|sim2real|embodied|isaac ?lab|realman|libero|robosuite|franka|so101|so 101|gripper\w*)\b|机器人|机械臂|具身',re.I)
IRRELEVANT = re.compile(r'\b(?:vrchat|minecraft|roblox|metahuman|vtuber|vroid|mixamo avatar|second life|fortnite|gmod|avatar rig|character rig|npc|game character|character animation|furry|skyrim|godot game|roblox game|unreal engine game|discord bot|trading bot|rag chatbot|self driving car|quadcopter|quadrotor|drones?|uav)\b|游戏角色|自动驾驶|无人机|虚拟主播',re.I)
ASSET = re.compile(r'\.(?:py|cpp|cc|c|h|hpp|rs|js|tsx?|ino|urdf|xml|xacro|ipynb|onnx|pt|stl|sldprt|step|yaml|launch|sh|toml|cu|m|go|so|whl|safetensors|zip|mjcf|parquet|hdf5)$',re.I)
SOURCE_DIR = re.compile(r'^(?:src|tests?|tools|scripts?|examples?|data(?:sets?)?|policy|policies|meshes|models?|code|urdf|ros2?|robots?|packages?|hardware|software|firmware|python|sim|simulation|deploy|train|control|controllers?|learning|sdk|assets|configs?|configurations?|weights?|checkpoints?|cad|envs|lib|applications?|modules?|launch|isaaclab|tasks?|resources?|mjcf|drivers?)(?:$|[_-])',re.I)


def clean(text):
    return re.sub(r'\s+',' ',re.sub('[^a-zA-Z0-9\u4e00-\u9fff]+',' ',text)).strip()


def metadata(repo):
    return clean(' '.join([repo['nameWithOwner'],repo['description'] or '',
                      *[n['topic']['name'] for n in repo['repositoryTopics']['nodes']]]))


def eligible(repo):
    return (not (repo['isPrivate'] or repo['isArchived'] or repo['isFork']) and repo['diskUsage']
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


def classify(repo,d,readme):
    name=repo['nameWithOwner'].lower()
    main=metadata(repo)
    if IRRELEVANT.search(main) and not re.search(r'humanoid robot|robotic hand|robot use agent',main,re.I):
        return None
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



NOISE = re.compile(r'\b(?:paper(?:s|s? (?:reading|search|digest|weekly|monitor|hub|garden|agent|radar|data|aggregator))|newsletter|blogs?|leaderboards?|portfolio|homepages?|project page|project website|personal website|personal skills|agent marketplace|daily news|arxiv|research daily|academic writing|learning notes|research notes|hackathon prep|price index|stock market|trending|commercial registry|filing anchored|public register of|research hub|market intelligence|company directory|robot directory|robotics directory|robotics index|daily radar|enterprise news|news platform|news aggregator|markdown notes|newsletter|product brochures|personal site|tracking database|static site|website for|website of|3d game|strategy game|arcade game|endless runner|stock research|job board|game assets?|game engine|astrbot|godot|cyberpunk|ragdoll|iron man|meme coin|etfs?|space station|iss|satellites?|blockchain|robot stocks?|price comparison|blender addon|blender plugin|ai girlfriend|roleplay|role play|satellite tracker|spacecraft|3d portfolio|virtual reality game|anime|movie|sci fi|unity game|metaverse|horror game|ai news|minecraft|avatars?|vrm|motion graphics|trading|cryptocurrency|discord|tokenomics|interview prep|robot prices?|job listings|survey of|notes on)\b|学习笔记|追踪数据|知识库|全网工作汇总|论文与博客|拟人|角色扮演|游戏引擎|日报|论文阅读|周报|论文追踪|学术主页|个人主页|量化交易',re.I)
TECH = re.compile(r'\b(?:mujoco|mjx|mjlab|isaac\w*|ros2?|ros 2|biped\w*|reinforcement learning|imitation learning|sim2real|retarget\w*|simulat\w*|robot learning|robot arms?|dexterous|humanoid robots?|kinematics|locomotion|controller|fw|hardware|servo\w*|firmware|grasp\w*|teleop\w*|manipulation|actuator\w*|robot control|unitree|g1|leap hand|h1|robotics?|urdf|motors?|motion tracking|embodied ai|ppo|walking|vla|robocup|mimic|embodiment|libero|gymnasium|hardware|physical ai|robot platforms?)\b|机器人|机械臂|灵巧|运动控制|仿真|遥操作|人形|执行器',re.I)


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


def relevant(repo,d,doc):
    if (not basic(repo,d) or
            re.search(r'code (?:is )?coming soon|code will be (?:available|released)|mirror of |镜像仓库|代码即将开源', (repo['description'] or '')+' '+doc[:1500], re.I)):

        return None
    name=repo['nameWithOwner'].lower()
    if name in UNRELATED or name.split('/')[0]==name.split('/')[1] or re.search(r'(?:/website$|/daily-|[-_]radar$|[-_]site$|/\.github$|[-_]project[-_]page$|/listedfacts$|[-_]product[-_]docs$|[-_]robotics[-_]tracker$|/bestofrobots$|/sciencegym$|/tsubuyai-tech$|/enganim$|/blender_lattice$|/ai-voice-bot_v1$|[-_.]daily$|robot[s-]*monitor$|price-index|intelligence-dashboard|research-hub|physical-ai-dashboard|robotics-intelligence$|robotetfs|news-digest|embodied-textbook|[.]com$)',name):
        return None
    topic=classify(repo,d,doc)
    if not topic:
        return None
    if NOISE.search(clean(name.split('/')[1])) or NOISE.search(clean((repo['description'] or '')[:145])):
        return None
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


# When a report is still being written, use only identifiable tasks and
# platforms from the repository metadata. The report takes precedence.
PLATFORMS = [
    (r'\b(?:unitree )?g1\b', '宇树 G1'), (r'\bunitree h1\b','宇树 H1'),
    (r'\bunitree h2\b','宇树 H2'), (r'booster t1','Booster T1'), (r'booster k1','Booster K1'),
    (r'\bmicro ?duck\b','Microduck'), (r'\bso ?(?:arm ?)?101\b','SO-101 机械臂'),
    (r'\ballegro hand\b','Allegro Hand'), (r'shadow hand','Shadow Hand'),
    (r'\bwuji hand\b','无极灵巧手'), (r'\bfranka\b','Franka 机械臂'),
    (r'\bisaac lab\b','Isaac Lab'), (r'\bmujoco\b','MuJoCo'), (r'\bmjlab\b','mjlab'),
    (r'\bros ?2\b','ROS 2'), (r'\bisaac sim\b','Isaac Sim')]
TASKS = [
    (r'fall recovery|get up|stand up|跌倒恢复','训练跌倒后的起身动作'),
    (r'push recovery|抗扰','测试受推后的平衡恢复能力'),
    (r'stair|爬楼梯','训练上下楼梯的步态'),
    (r'soccer|football|足球','模拟机器人足球比赛中的运动和决策'),
    (r'dance|dancing|舞蹈','将舞蹈动作映射到机器人关节'),
    (r'locomotion|gait|walking|步态|行走','训练和测试行走步态'),
    (r'balanc|平衡','研究运动中的姿态与平衡控制'),
    (r'odometry|里程计','根据传感器信号估计机器人运动轨迹'),
    (r'navigation|导航','规划机器人到达目标位置的移动路线'),
    (r'retarget|重定向','将人体动作映射到机器人关节'),
    (r'teleop|遥操作','通过远程输入实时控制机器人动作'),
    (r'motion tracking|imitation|动作模仿|动作跟踪','跟踪和复现示范动作'),
    (r'in hand rotation|reorient|手内旋转','控制手指调整手中物体的朝向'),
    (r'pick and place|pick place|抓放','控制机械臂抓取物体并放到指定位置'),
    (r'grasp|抓取','规划和执行物体抓取动作'),
    (r'tactile|触觉','处理接触时的触觉信号'),
    (r'emg|肌电','用肌电信号控制手指运动'),
    (r'gesture|手势','识别手势并映射为控制指令'),
    (r'kinematics|运动学','计算各关节与末端执行器的位姿关系'),
    (r'voice|speech|语音','通过语音与机器人交互'),
    (r'task planning|任务规划','把任务指令分解成可执行的动作'),
    (r'benchmark|evaluation|评测','在基准任务上评估不同策略的表现'),
    (r'robot use agent|robotic agent|机器人智能体','通过智能体规划和执行机器人任务'),
    (r'cad|3d print|3d 打印','设计机器人结构并制作实体零件'),
    (r'firmware|固件','开发硬件驱动和底层控制固件'),
    (r'dataset|数据集','整理和读取机器人实验数据'),
    (r'reinforcement learning|强化学习','用强化学习训练运动控制策略'),
    (r'simulator|simulation|仿真','在物理仿真中测试机器人控制方法')]


def purpose(repo,doc,topic):
    about=(repo.get('description') or '').strip()
    if (12<=len(about)<=140 and len(re.findall(r'[一-鿿]',about))>=10 and
            not re.search(r'https?://|[|<>]|更新日志|提交记录|发布版本',about)):
        return about.rstrip('。')+'。'
    subject={'Humanoid':'人形机器人','Dex Hand':'灵巧手','RUA':'机器人智能体','Manipulation':'机器人操作'}[topic]
    header=clean(about+' '+repo['nameWithOwner'].split('/')[1]).lower()
    intro=clean(re.sub(r'https?://\S+|<[^>]+>',' ',doc[:1000])).lower()
    def match(patterns):
        return next((value for text in (header,intro) for pattern,value in patterns if re.search(pattern,text)),None)
    task=match(TASKS)
    if not task:
        return None
    platform=match(PLATFORMS)
    if platform=='宇树 G1' and 'agibot' in header:
        platform='智元 G1'
    return f'面向{platform or subject}，用于{task}。'


def save_rows(rows):
    folder=Path('projects/scan')
    folder.mkdir(parents=True,exist_ok=True)
    for on in sorted({row['date'] for row in rows}):
        path=folder/(on+'.json')
        old=json.loads(path.read_text()) if path.exists() else []
        merged={p['node']:p for p in old}
        for item in rows:
            if item['date']==on:
                merged[item['node']]=item
        ordered=sorted(merged.values(),key=lambda r:r['repo'].lower())
        if ordered!=old:
            path.write_text(json.dumps(ordered,indent=2,ensure_ascii=False)+'\n')


def window(now):
    midnight=now.astimezone(TZ).replace(hour=0,minute=0,second=0,microsecond=0)
    return midnight-timedelta(days=7),midnight-timedelta(seconds=1)


def scan(now,cache):
    low,high=window(now)
    print('Beijing creation dates:',low.date(),'through',high.date(),flush=True)
    repos=run_search(QUERIES,low,high,cache)
    previous={p['node']:p for f in Path('projects/scan').glob('*.json')
              if str(low.date())<=f.stem<=str(high.date()) for p in json.loads(f.read_text())}
    reviewed=set(json.loads(Path('scripts/reviewed_projects.json').read_text()))
    ids=[k for k,r in repos.items() if k not in reviewed and eligible(r) and is_new(r,low,high)]
    print('New public non-fork candidates:',len(ids),flush=True)
    rows=[]
    for d in batches(DETAIL,ids,{},cache):
        k=d['id']
        if not is_new(d,low,high) or d['createdAt']!=repos[k]['createdAt']:
            continue
        if k in previous:
            rows.append(dict(previous[k],repo=d['nameWithOwner'],stars=d['stargazerCount']))
            continue
        doc=((d.get('object') or {}).get('text') or '')[:5000]
        topic=relevant(repos[k],d,doc)
        if not topic:
            continue
        summary=purpose(repos[k],doc,topic)
        if not summary:
            print('Needs report review:',d['nameWithOwner'])
            continue
        rows.append(dict(node=k,repo=d['nameWithOwner'],createdAt=d['createdAt'],
                         date=day(d['createdAt']),stars=d['stargazerCount'],topic=topic,summary=summary))
    save_rows(rows)
    print('New repositories in window:',len(rows))
    print('Created yesterday:',sum(r['date']==str(high.date()) for r in rows))


if __name__=='__main__':
    with tempfile.TemporaryDirectory() as folder:
        scan(datetime.now(TZ),Path(folder))
