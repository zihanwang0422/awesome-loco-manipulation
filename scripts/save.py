"""Only the owner-gated save workflow calls this entry point."""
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

if __name__=='__main__':
    save(requested_key(os.environ.get("PAPER",""),os.environ.get("SUBJECT","")))
