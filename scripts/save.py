"""Shared selection entry point for the local web mirror and owner workflow."""
import os
import re
from library import save

def requested_key(paper,subject):
    if not paper:
        match=re.fullmatch(r'\[Loco Papers\] ([a-f0-9]{24})',subject)
        paper=match[1] if match else ''
    if not re.fullmatch('[a-f0-9]{24}',paper):
        raise ValueError('Invalid paper selection')
    return paper

def request(paper,subject,destination='',source=''):
    if not paper:
        match=re.fullmatch(r'\[Loco Papers\] ([a-f0-9]{24})(?: (\d+(?:\.\d+){0,2})(?: (\d+(?:\.\d+){0,2}))?)?',subject)
        if not match:
            raise ValueError('Invalid issue request')
        paper,destination,source=match.groups('')
    return requested_key(paper,''),destination,source


if __name__=='__main__':
    try:
        save(*request(os.getenv('PAPER',''),os.getenv('SUBJECT',''),
                      os.getenv('DESTINATION',''),os.getenv('SOURCE','')))
    except ValueError as exc:
        print('Invalid selection:', exc)
        raise SystemExit(2)
