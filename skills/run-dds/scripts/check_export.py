"""Check SolveSomething article fragments locally. No network or WordPress access."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urljoin, urlsplit
import argparse, re

class Scan(HTMLParser):
    def __init__(self):
        super().__init__()
        self.nodes, self.stack = [], []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        node = dict(tag=tag, classes=(a.get('class') or '').split(), id=a.get('id'),
                    href=a.get('href') or '', text='', parents=self.stack.copy())
        self.nodes.append(node)
        if tag not in 'area base br col embed hr img input link meta param source track wbr'.split():
            self.stack.append(node)
    def handle_data(self, data):
        for node in self.stack:
            node['text'] += data
    def handle_endtag(self, tag):
        if not self.stack or self.stack.pop()['tag'] != tag:
            raise ValueError('Unbalanced closing tag '+tag)
    def select(self, cls):
        return [n for n in self.nodes if cls in n['classes']]

def check(html, fictional=False):
    s = Scan()
    s.feed(html)
    s.close()
    errors = []
    def require(ok, label):
        if not ok:
            errors.append(label)
    require(not s.stack, 'unclosed tags')
    ids = [n['id'] for n in s.nodes if n['id']]
    phases = ['phase-'+str(i) for i in range(1,9)]
    require(len(ids)==len(set(ids)), 'duplicate IDs')
    require([n['id'] for n in s.select('dds-phase')]==phases, 'phase order')
    require([n['id'] for n in s.select('dds-phase-summary')]==[p+'-visual' for p in phases], 'visual targets')
    def inside(n,p):
        return any(a['id']==p for a in n['parents'])
    links=s.select('dds-skim-next')
    require(len(links)==7, 'next link count')
    for i,n in enumerate(links[:7],2):
        target=phases[i-1]
        title=next((a['text'] for a in s.nodes if a['tag']=='h2' and inside(a,target)), '')
        name=re.sub(r'^phase\s*\d+\W*','',title.strip().lower())
        label=n['text'].lower()
        require(inside(n,phases[i-2]) and n['href']=='#'+target+'-visual' and
                ((name and name in label) or re.search(r'\bphase\s*'+str(i)+r'\b',label)), 'next visual '+target)
    returns=s.select('dds-phase-return-inline')
    require(len(returns)==8 and all(inside(n,p) and n['href']=='#dds-reading-phases' for p,n in zip(phases,returns)), 'phase returns')
    actions=s.select('dds-reader-actions')
    require(len(actions)==1 and actions[0]['tag']=='ul' and inside(actions[0],'phase-8'), 'reader actions')
    urls=[urlsplit(urljoin('https://solvesomething.com/',n['href'])) for n in s.nodes
          if n['tag']=='a' and any('dds-reader-actions' in a['classes'] for a in n['parents'])]
    require(len(urls)==4 and all(u.scheme=='https' and u.netloc=='solvesomething.com' and u.path!='/' for u in urls)
            and urls[1].path=='/worksheets/' and urls[3].path=='/contact/', 'public destinations')
    notes=s.select('dds-editorial-note')
    require(len(notes)==1 and notes[0]['tag']=='p' and re.search(r'\bAI\b',notes[0]['text'],re.I)
            and (not fictional or 'fiction' in notes[0]['text'].lower()), 'AI provenance')
    body=' '.join(n['text'] for n in s.nodes if not n['parents'])
    require(not re.search(r'this blueprint was produced with|a method created by William Hambleton Bishop',body,re.I),'body credit')
    require(not re.search(r'reply here|how would you like to proceed|publish this blueprint|private exercise',body,re.I),'chat instructions')
    return errors

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('file',type=Path)
    parser.add_argument('--fictional',action='store_true')
    args=parser.parse_args()
    failures=check(args.file.read_text(encoding='utf-8'),args.fictional)
    if failures:
        raise SystemExit(', '.join(failures))
    print('PASS - structural checks only. Verify link relevance and rendered layout separately.')

