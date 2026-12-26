"""Translate newly fetched public abstracts with a local Hy-MT2 server."""
from collections import Counter
from concurrent.futures import ThreadPoolExecutor, as_completed
import hashlib
import json
from pathlib import Path
import re
import sys
import time
import unicodedata
from urllib.request import Request, urlopen

# Include only relevant terms in each prompt. Longer phrases take precedence.
TERMS = {
    'loco-manipulation':'移动操作', 'whole-body control':'全身控制',
    'whole-body':'全身', 'in-hand manipulation':'手内操作',
    'dexterous manipulation':'灵巧操作', 'dexterous hand':'灵巧手',
    'robotic manipulation':'机器人操作', 'mobile manipulation':'移动操作',
    'manipulation':'操作', 'manipulator':'机械臂', 'end-effector':'末端执行器',
    'gripper':'夹爪', 'grasping':'抓取', 'locomotion':'运动',
    'humanoid robot':'人形机器人', 'motion retargeting':'动作重定向',
    'motion tracking':'动作跟踪', 'teleoperation':'遥操作', 'embodied intelligence':'具身智能',
    'embodied agent':'具身智能体', 'agent':'智能体', 'policy':'策略',
    'policies':'策略', 'demonstrations':'示范数据', 'rollouts':'策略执行轨迹',
    'action chunking':'动作分块', 'tactile sensing':'触觉感知',
    'vision-language-action':'视觉-语言-动作', 'reinforcement learning':'强化学习',
    'imitation learning':'模仿学习', 'sim-to-real':'仿真到现实',
    'domain randomization':'域随机化', 'generalization':'泛化',
    'affordance':'可供性', 'proprioception':'本体感知', 'foundation model':'基础模型',
    'compliance':'柔顺性', 'degrees of freedom':'自由度', 'benchmark':'基准',
    'egocentric':'第一人称视角', 'ablation':'消融', 'zero-shot':'零样本',
    'percentage points':'个百分点', 'cross-embodiment':'跨本体', 'embodiment':'机器人本体',
    'robot learning':'机器人学习', 'world model':'世界模型', 'out-of-distribution':'分布外',
    'human demonstrations':'人类示范', 'contact-rich':'接触密集型',
}
CHINESE = re.compile('[一-鿿]')


def digest(text):
    return hashlib.sha256(text.encode()).hexdigest()


def chinese(text):
    return len(CHINESE.findall(text)) > max(12, len(text)*0.22)


def instructions(text, retry=False):
    lower = text.lower().replace('–', '-')
    glossary = []
    for term, translation in TERMS.items():
        if re.search(r'\b'+re.escape(term)+r's?\b', lower):
            glossary.append(term+' 翻译成 '+translation)
            lower = lower.replace(term,'')
    prefix = '参考下面的翻译：\n'+'\n'.join(glossary[:10])+'\n' if glossary else ''
    if retry:
        prefix += '请逐句完整翻译，保留所有阿拉伯数字、数学符号、模型名称和单位，不要转换数值或省略实验结果。\n'
    return prefix+'将以下文本翻译为简体中文，注意只需要输出翻译后的结果，不要额外解释：\n\n'+text


def translate(text, port, retry=False):
    payload=dict(model='local',messages=[dict(role='user',content=instructions(text,retry))],
                 temperature=0.15 if not retry else 0.42,top_p=0.65,top_k=20,
                 repeat_penalty=1.03,max_tokens=1150,seed=712 if not retry else 433)
    req=Request(f'http://127.0.0.1:{port}/v1/chat/completions',
                data=json.dumps(payload).encode(), headers={'Content-Type':'application/json'})
    with urlopen(req,timeout=500) as response:
        result=json.load(response)['choices'][0]
    if result.get('finish_reason')=='length':
        raise ValueError('Truncated translation')
    return polish(text, ' '.join(result['message']['content'].split()))


def polish(src, text):
    # Normalize numeric typography and distinguish absolute gains from relative changes.
    text = re.sub(r'(?<=\d)[,，]\s+(?=\d{3}(?!\d))', ',', text)
    text = text.replace('点-wise','逐点').replace('远程操作员','遥操作员').replace('自我中心视角','第一人称视角')
    for number in re.findall(r'(?<![\w.])(\d+(?:\.\d+)?)\s*(?:\$?\s*percentage points?|pp\b)', src, re.I):
        if not re.search(r'(?<![\d.])'+re.escape(number)+r'\s*\\?%',src):
            text=re.sub(r'(?<![\d.])'+re.escape(number)+r'\s*[%％]',number+' 个百分点',text)
    text=text.replace('剧集','回合').replace('跨实体','跨本体').replace('跨实施例','跨本体')
    text=text.replace('人形生物','人形机器人').replace('人类机器人','人形机器人')
    text=text.replace('自我中心的','第一人称视角的').replace('运动重新映射','动作重定向')
    # Keep parameter counts, SI prefixes and camera-ready math readable outside TeX.
    for n, unit in re.findall(r'(?<![\w.])(\d+(?:\.\d+)?)([BMKk])\b',src):
        if unit=='B' and n+'0B' not in src:
            text=re.sub(r'(?<![\d.])'+re.escape(n)+'0B',n+'B',text)
        if unit in ('k','K') and n+'万' in text and n+'0k' not in src.lower():
            text=re.sub(r'(?<![\d.])'+re.escape(n)+r'万',f'{float(n)/10:g} 万',text)
    text=re.sub(r'\\(?:textbf|textit|texttt|url)\{([^{}]*)\}',r'\1',text)
    text=re.sub(r'\\(?:href|textcolor)\{[^{}]*\}\{([^{}]+)\}',r'\1',text)
    def formula(m):
        expr=m[1]
        for token,word in [(r'\times','×'),(r'\pm','±'),(r'\delta','δ'),(r'\pi','π'),
                           (r'\eta','η'),(r'\mathbb{R}','ℝ'),(r'\mathbb S','𝕊'),(r'^\circ','°'),(r'\%','%')]:
            expr=expr.replace(token,word)
        expr=re.sub(r'\^\{?(\d+)\}?',lambda v:v[1].translate(str.maketrans('0123456789','⁰¹²³⁴⁵⁶⁷⁸⁹')),expr)
        return expr.replace('π_{0.5}','π0.5').replace('η_0','η₀').replace('δ_1','δ₁')
    text=re.sub(r'\$([^$]{1,60})\$',formula,text)
    return text.replace(r'\,',' ').replace(r'\%','%')


def numbers(text):
    text=unicodedata.normalize('NFKC',text)
    text=re.sub(r'https?://\S+', '', text)
    text=re.sub(r'(?<=\d),\s*(?=\d{3}(?!\d))', '', text)
    return Counter(re.findall(r'\d+(?:\.\d+)?',text))


def acceptable(src, zh):
    return (chinese(zh) and .11*len(src)<len(zh)<.92*len(src)
            and not re.search(r'(.{14,}?)\1{2,}',zh)
            and not re.search(r'(?i)^(?:以下是|好的，|参考下面|将以下文本|翻译结果|译文[：:])',zh))


def score(src,zh):
    if not acceptable(src,zh):
        return 10000
    a,b=numbers(src),numbers(zh)
    # Missing quantities and changed percentages merit a second pass.
    percent = abs(src.count('%')-zh.count('%'))
    return sum((a-b).values())+sum((b-a).values())+percent


def render(row):
    src=row.get('abstract','')
    if chinese(src):
        return src
    if src and row.get('translatedFrom')==digest(src) and chinese(row.get('zh','')):
        return row['zh']
    return ''


def pending(data):
    return [key for key,row in data.items() if row.get('abstract') and not render(row)]


def write(path, data):
    tmp=path.with_suffix('.tmp')
    tmp.write_text(json.dumps(data,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
    tmp.replace(path)


def run(path, port, workers, limit=0):
    data=json.loads(path.read_text())
    todo=pending(data)
    started=time.monotonic()
    def task(key):
        if limit and time.monotonic()-started>=limit:
            return
        src=data[key]['abstract']
        result=translate(src,port)
        if score(src,result):
            try:
                other=translate(src,port,True)
                if score(src,other)<score(src,result):
                    result=other
            except Exception:
                pass
        if acceptable(src,result):
            return result
    done=0
    with ThreadPoolExecutor(max_workers=workers) as pool:
        futures={pool.submit(task,key):key for key in todo}
        for future in as_completed(futures):
            key=futures[future]
            try:
                zh=future.result()
            except Exception as exc:
                print('Translation pending:',key[:50],type(exc).__name__,flush=True)
                continue
            if not zh:
                continue
            row=data[key]
            row.update(zh=zh,translatedFrom=digest(row['abstract']))
            done+=1
            if done%5==0 or done==1:
                write(path,data)
                print(f'Translated {done}/{len(todo)} in {time.monotonic()-started:.1f}s',flush=True)
    write(path,data)
    if remaining:=pending(data):
        print(f'::warning::{len(remaining)} weekly abstracts still await translation.')


if __name__=='__main__':
    path=Path(sys.argv[1])
    if len(sys.argv)==2:
        print(len(pending(json.loads(path.read_text()))))
    else:
        run(path,*map(int,sys.argv[2:]))
