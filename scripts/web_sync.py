"""Owner-only loopback bridge. Acknowledge durable web edits before mirroring them."""
from contextlib import closing
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import re
import sqlite3
import subprocess
import sys
import tempfile
import threading
import time
from urllib.parse import urlsplit
from uuid import uuid4

ROOT = Path(__file__).resolve().parents[1]
ORIGIN = 'https://zihanwang0422.github.io'
SITE = '/awesome-loco-manipulation/'
REMOTE = 'https://github.com/zihanwang0422/awesome-loco-manipulation.git'
SERVER = ('127.0.0.1', 18771)
STATE = Path.home()/'.local/state/loco-papers/edits.sqlite3'
TOKEN = re.compile(r'[0-9a-f]{8}(?:-[0-9a-f]{4}){3}-[0-9a-f]{12}')
CATEGORY = re.compile(r'[1-8](?:\.[1-9][0-9]?){0,2}')


def validate(data):
    if not isinstance(data, dict) or set(data)-{'id','paper','source','destination','preview'}:
        raise ValueError('Unexpected request')
    op = data.get('id',str(uuid4()))
    paper = data.get('paper','')
    source, target = data.get('source',''), data.get('destination','')
    if not all(isinstance(s,str) for s in (op,paper,source,target)):
        raise ValueError('Invalid types')
    if not TOKEN.fullmatch(op) or not re.fullmatch('[0-9a-f]{24}',paper):
        raise ValueError('Invalid operation or paper')
    if (source and not target) or any(v and not CATEGORY.fullmatch(v) for v in (source,target)):
        raise ValueError('Invalid category')
    if type(data.get('preview',False)) is not bool:
        raise ValueError('Invalid preview flag')
    return op,paper,source,target


class Queue:
    def __init__(self, path):
        self.path = path
        self.wake = threading.Event()
        path.parent.mkdir(mode=0o700,parents=True,exist_ok=True)
        with closing(sqlite3.connect(path)) as db, db:
            db.execute("""CREATE TABLE IF NOT EXISTS edits(
                id TEXT PRIMARY KEY, paper TEXT, source TEXT, target TEXT, state TEXT)""")
        self.wake.set()  # Recover any edits accepted before a restart.

    def submit(self, edit):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.execute("INSERT OR IGNORE INTO edits VALUES(?,?,?,?,'queued')",edit)
            row=db.execute('SELECT paper,source,target,state FROM edits WHERE id=?',(edit[0],)).fetchone()
            if row[:3]!=edit[1:]:
                raise ValueError('Operation ID reused')
        if row[3]=='queued':
            self.wake.set()
        return row[3]

    def statuses(self, ids):
        if not isinstance(ids,list) or not 1<=len(ids)<=100 or not all(
                isinstance(v,str) and TOKEN.fullmatch(v) for v in ids):
            raise ValueError('Invalid operation list')
        placeholders=','.join('?' for _ in ids)
        with closing(sqlite3.connect(self.path)) as db:
            return dict(db.execute('SELECT id,state FROM edits WHERE id IN ('+placeholders+')',ids))

    def pending(self):
        with closing(sqlite3.connect(self.path)) as db:
            return db.execute("""SELECT id,paper,source,target FROM edits
                                 WHERE state='queued' ORDER BY rowid LIMIT 40""").fetchall()

    def finish(self, results):
        with closing(sqlite3.connect(self.path)) as db, db:
            db.executemany('UPDATE edits SET state=? WHERE id=?',results)


def mirror(edits, remote=REMOTE, dry_run=False):
    """Apply IDs to a clean copy of current main. Never touch the user's checkout."""
    env=dict(os.environ,GIT_TERMINAL_PROMPT='0',GIT_LFS_SKIP_SMUDGE='1')
    with tempfile.TemporaryDirectory(prefix='paper-edits-') as folder:
        def git(*args):
            subprocess.run(['git',*args],cwd=folder,env=env,check=True,timeout=120,
                           stdout=subprocess.DEVNULL)

        # Reuse local objects, with all writes and remote fetches in the disposable clone.
        git('clone','--quiet','--no-checkout','--no-hardlinks',str(ROOT),'.')
        git('remote','set-url','origin',remote)
        git('fetch','--quiet','--no-tags','origin','main')
        git('checkout','--quiet','--detach','FETCH_HEAD')
        results=[]
        for op,paper,source,target in edits:
            # Only the installed library code runs, even when main has changed.
            request=dict(env,PAPER=paper,SOURCE=source,DESTINATION=target)
            result=subprocess.run([sys.executable,str(ROOT/'scripts/save.py')],
                                  cwd=folder,env=request,timeout=45)
            if result.returncode==2:
                results.append(('conflict',op))
                continue
            result.check_returncode()
            git('add','--','README.md','manipulation.md','dexterous_manipulation.md','locomotion.md')
            if (Path(folder)/'selected').is_dir():
                git('add','--','selected/')
            results.append(('done',op))
        git('diff','--cached','--check')
        changed=subprocess.run(['git','diff','--cached','--quiet'],cwd=folder,env=env)
        if changed.returncode==1:
            git('-c','user.name=Loco Papers','-c','user.email=115009604+zihanwang0422@users.noreply.github.com',
                'commit','--quiet','-m','Sync web bookmark categories')
            git('push','--quiet',*(['--dry-run'] if dry_run else []),'origin','HEAD:main')
        else:
            changed.check_returncode()
        return results


def worker(queue):
    backoff=3
    while True:
        queue.wake.wait()
        queue.wake.clear()
        time.sleep(.65)  # Group a rapid save and category change into one push.
        try:
            while batch:=queue.pending():
                queue.finish(mirror(batch))
                backoff=3
        except Exception as exc:
            print('Mirror deferred, will retry:',type(exc).__name__,flush=True)
            queue.wake.wait(backoff)
            backoff=min(backoff*2,300)
            queue.wake.set()


class Requests(BaseHTTPRequestHandler):
    def allowed(self):
        return (self.headers.get('Host')=='127.0.0.1:18771' and self.headers.get('Origin')==ORIGIN
                and self.path in ('/save','/status'))

    def respond(self,status,data=None):
        body=json.dumps(data).encode() if data is not None else b''
        self.send_response(status)
        self.send_header('Access-Control-Allow-Origin',ORIGIN)
        self.send_header('Access-Control-Allow-Methods','POST, OPTIONS')
        self.send_header('Access-Control-Allow-Headers','Content-Type, X-Loco-Papers')
        self.send_header('Access-Control-Allow-Private-Network','true')
        self.send_header('Cache-Control','no-store')
        self.send_header('Content-Type','application/json')
        self.send_header('Content-Length',str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def do_OPTIONS(self):
        self.respond(204 if self.allowed() else 403)

    def do_POST(self):
        ref=urlsplit(self.headers.get('Referer',''))
        if (not self.allowed() or self.headers.get('X-Loco-Papers')!='save' or
            self.headers.get_content_type()!='application/json' or ref.path not in (SITE,SITE+'index.html') or
            ref.scheme+'://'+ref.netloc!=ORIGIN):
            return self.respond(403)
        try:
            size=int(self.headers.get('Content-Length',0))
            if not 1<=size<=(4600 if self.path=='/status' else 300):
                return self.respond(400)
            data=json.loads(self.rfile.read(size))
            if self.path=='/status':
                return self.respond(200,self.server.queue.statuses(data.get('ids')))
            edit=validate(data)
            if data.get('preview'):
                return self.respond(202,dict(state='preview'))
            state=self.server.queue.submit(edit)
            self.respond(202 if state=='queued' else 200,dict(state=state))
        except (AttributeError,ValueError):
            self.respond(400)
        except sqlite3.Error:
            self.respond(503)


def main():
    os.umask(0o077)
    with ThreadingHTTPServer(SERVER,Requests) as server:
        server.queue=Queue(STATE)
        threading.Thread(target=worker,args=(server.queue,),daemon=True).start()
        server.serve_forever()


if __name__=='__main__':
    main()
