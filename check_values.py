"""Validate transcription consistency; this does not replicate agent experiments."""
from pathlib import Path
from decimal import Decimal as D
from statistics import median
import csv, re, json
P=Path(__file__).resolve().parent
def read(k):
    with open(P/'data'/k,encoding='utf-8') as f:
        return list(csv.DictReader(f))
ledger=read('evidence_ledger.csv')
keys={r['citation_key'] for r in ledger}
b=json.loads((P/'data/bibliographic_metadata.json').read_text())
assert keys==set(b)
for file in ['references.bib','references-print.bib']:
    entries=(P/file).read_text()
    assert keys==set(re.findall(r'^\@\w+\{([^,]+),',entries,re.M))
    for r in ledger:
        assert r['primary_url'] in entries and b[r['citation_key']]['url']==r['primary_url'],r['citation_key']
tex='\n'.join(f.read_text() for f in (P/'sections').glob('*.tex'))
cited={k.strip() for c in re.findall(r'\\cite[tp]?(?:\[[^\]]*\])*\{([^}]+)\}',tex) for k in c.split(',')}
assert keys==cited,keys.symmetric_difference(cited)
for r in read('hyperagents_transfer.csv'):
    assert median([D(r['run'+str(i)])for i in range(1,6)])==D(r['median'])
dirs=[1,-1,1,1,1,-1]
cnt=[0]*6
for r in read('rsi4s_deltas.csv'):
    win=[D(x)*sgn>0 for x,sgn in zip(list(r.values())[1:-1],dirs)]
    assert sum(win)==int(r['favorable'])
    cnt=[a+b for a,b in zip(cnt,win)]
assert cnt==[3,3,4,2,5,5] and sum(cnt)==22
net=[]
for r in read('replay.csv'):
    assert D(r['gain_pct'])-D(r['loss_pct'])==D(r['net_pp'])==D(r['candidate_accuracy_pct'])-D(r['parent_accuracy_pct'])
    net.append(D(r['net_pp']))
assert net[1]-net[0]==D('8.1')
assert round((1-3234/8634)*100,1)==62.5
assert round((1-90.7/162.6)*100,1)==44.2
assert round(100*173/189,1)==91.5
print(len(keys),'unique cited works. Transfer medians, metric directions, replay, compute and SAHOO arithmetic agree.')
