"""Clear only public folder memberships proven present in main AND the deployed Pages index."""
from collections import defaultdict
import json
from pathlib import Path
import re
import time

import bookmarks
import library

SITE='https://zihanwang0422.github.io/awesome-loco-manipulation/index.json'
SOURCE=re.compile(r'https://(?:www\.)?(?:alphaxiv|arxiv)\.org/(?:abs|pdf)/(\d{4}\.(?:\d{4,5}|[a-z][a-z0-9-]+))(?:v\d+)?(?:\.pdf)?/?')
TYPES={'custom','default-to-read','default-reading','default-completed'}


def indexed(items):
    result=set()
    for p in items:
        match=SOURCE.fullmatch(p['paper'])
        if match and p['sections'] and not library.excluded(p['title'],match[1]):
            result.add(match[1])
    return result


def confirmed(files, page):
    _, local=library.curated(files)
    return indexed(local.values()) & indexed(page['items'])


def plan(folders, verified):
    result=defaultdict(set)
    for f in folders:
        if f['type'] not in TYPES:
            continue
        for p in f['papers']:
            if p['type']!='public':
                continue
            key=re.sub(r'^(\d{4}\.\d{4,5})v\d+$',r'\1',p['universal_paper_id'])
            if key in verified and not library.excluded(p['title'],key):
                result[f['folder_id']].add(key)
    return result


def clear(call, verified, *, allowed=None, pause=1):
    # Reread after each pass to expose the next window of large folders.
    done=set()
    for _ in range(12):
        folders=bookmarks.read_library(call)
        groups=plan(folders,verified)
        batch={(fid,k) for fid,keys in groups.items() for k in keys
               if allowed is None or (fid,k) in allowed}
        if not batch:
            if any(f.get('papers_truncated') for f in folders):
                print('::warning::Folder window still truncated. Older entries may require manual reconciliation.')
            return len(done)
        if batch & done:
            raise RuntimeError('Membership verification failed. Retry after library refresh.')
        for fid in sorted(groups):
            keys=sorted(k for f,k in batch if f==fid)
            for n in range(0,len(keys),50):
                part=keys[n:n+50]
                reply=json.loads(call('remove_papers_from_folder',dict(folder_id=fid,paper_ids_or_urls=part)))
                if (reply.get('folder_id')!=fid or reply.get('not_found') or
                    set(reply['removed'])|set(reply.get('not_in_folder',[]))!=set(part)):
                    raise RuntimeError('Unexpected folder update result')
                done.update((fid,k) for k in reply['removed'])
                print('Verified removals:',len(done),flush=True)
                time.sleep(pause)
    raise RuntimeError('Window limit reached. Continue on the next run.')


def main():
    from collect import mcp,fetch
    files={n:Path(n).read_text().splitlines() for n in library.FILES}
    verified=confirmed(files,json.loads(fetch(SITE+'?published='+str(time.time_ns()))))
    if not verified:
        raise RuntimeError('No deployment could be verified')
    mcp('initialize',dict(protocolVersion='2025-11-25',capabilities={},clientInfo=dict(name='paper-list',version='1')))
    def call(name,args):
        return mcp('tools/call',dict(name=name,arguments=args))['content'][0]['text']
    print('Confirmed memberships removed:',clear(call,verified))


if __name__=='__main__':
    main()
