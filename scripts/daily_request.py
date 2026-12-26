"""Check the owner's dated request before starting any cloud work."""
import json
import os
from pathlib import Path

from library import today, week_end


def validate(request, run):
    if request.get('run') != str(run) or request.get('target') != str(week_end(run)):
        raise ValueError('Stale or misdated request. Expected the previous Beijing day.')
    if request.get('mode') not in ('daily', 'preview'):
        raise ValueError('Expected daily or preview mode')
    return request['mode'] == 'preview'


if __name__ == '__main__':
    run = today()
    if os.environ['GITHUB_EVENT_NAME'] == 'push':
        preview = validate(json.loads(Path('automation/request.json').read_text()), run)
    else:
        preview = os.environ.get('PREVIEW') != 'false'
    message = f'Beijing day {week_end(run)} (00:00 inclusive to {run} 00:00 exclusive), preview={preview}'
    print(message)
    Path(os.environ['GITHUB_STEP_SUMMARY']).write_text(message+'\n')
    with open(os.environ['GITHUB_OUTPUT'], 'a') as output:
        print('preview='+str(preview).lower(), file=output)
