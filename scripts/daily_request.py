"""Check the owner's dated request before starting any cloud work."""
import json
import os
import subprocess
import time
from datetime import datetime, timezone
from zoneinfo import ZoneInfo
from pathlib import Path

from library import today, week_end


def validate(request, run):
    if request.get('run') != str(run) or request.get('target') != str(week_end(run)):
        raise ValueError('Stale or misdated request. Expected the previous Beijing day.')
    if request.get('mode') not in ('daily', 'preview'):
        raise ValueError('Expected daily or preview mode')
    return request['mode'] == 'preview'


def api(path):
    return json.loads(subprocess.check_output(
        ['gh', 'api', 'repos/' + os.environ['GITHUB_REPOSITORY'] + '/actions/' + path],
        timeout=30))


def published_today(run):
    # Workflow concurrency serializes triggers. A preview or a skipped run
    # can also be green, so require an actual successful Pages deployment.
    midnight = datetime.combine(run, datetime.min.time(), ZoneInfo('Asia/Shanghai'))
    since = midnight.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
    result = api('workflows/daily.yml/runs?branch=main&status=success&created=%3E%3D' + since)
    for previous in result['workflow_runs']:
        jobs = api(f"runs/{previous['id']}/jobs")['jobs']
        if any(j['name'] == 'library / publish' and j['conclusion'] == 'success' for j in jobs):
            return previous['id']
    return None


def plan(event, run):
    if event == 'workflow_dispatch':
        return os.environ.get('PREVIEW') != 'false', None
    if event == 'push':
        if validate(json.loads(Path('automation/request.json').read_text()), run):
            return True, None
    elif event != 'schedule':
        raise ValueError('Unexpected daily trigger')
    # A completed run can take a few seconds to appear in the success filter.
    for delay in (0, 30):
        if delay:
            time.sleep(delay)
        try:
            previous = published_today(run)
            if previous:
                return False, previous
        except (subprocess.SubprocessError, OSError, ValueError, KeyError) as exc:
            print(f'::warning::Cannot check prior deployments: {exc}')
    return False, None


if __name__ == '__main__':
    run = today()
    preview, previous = plan(os.environ['GITHUB_EVENT_NAME'], run)
    message = f'Beijing day {week_end(run)} (00:00 inclusive to {run} 00:00 exclusive), preview={preview}'
    if previous:
        message += f' — already published by run {previous}, skipping duplicate'
    print(message)
    Path(os.environ['GITHUB_STEP_SUMMARY']).write_text(message+'\n')
    with open(os.environ['GITHUB_OUTPUT'], 'a') as output:
        print('preview='+str(preview).lower(), file=output)
        print('execute='+str(previous is None).lower(), file=output)
