"""Audit the archived numbers without compiling or fetching anything."""
import csv, json, statistics as stats, re
from pathlib import Path
from collections import defaultdict
def audit(folder):
    def read(name):
        with (folder/(name+'.csv')).open() as f: return list(csv.DictReader(f))
    def js(name): return json.loads((folder/(name+'.json')).read_text())
    def table(name,keys,timing,counts):
        groups=defaultdict(list)
        for row in read(name):
            if int(row['round'])<0: continue
            if row[timing]=='':continue
            groups[tuple(row[k] for k in keys)].append(float(row[timing]))
        print(name,timing)
        for k,values in groups.items():
            n=counts[k[0]] if isinstance(counts,dict) else counts
            assert len(values)==n
            print('  ',k,len(values),[round(v,3) for v in stats.quantiles(values,n=4,method='inclusive')])
    cases=read('cases')
    assert len(cases)==37 and sum(r['want']=='reject' for r in cases)==25
    for r in cases:
        for k in ['Blood','Grace','Ichor','Rust-Value','Rust-Ignore']:assert r[k]==r['want']
    for r in read('edits'):
        if r['mode']=='dev':assert int(r['verified'])==34432+int(r['change'])
    assert len(js('moves'))==8
    for q in js('moves'): assert q['exit']==(q['test']=='moved')
    for row in read('timing'):
        assert row['out']==dict(linear='1042931114',mixed='484356662',json='100000')[row['task']]
    assert all(r['out']=='85580/25663533464' for r in read('logtiming'))
    assert all(r['out']=='1042931114' for r in read('condition'))
    for t,col,num in [('grep','sha256',5),('tree','sha256_sorted',3)]:
        g=defaultdict(set)
        for r in read(t): g[r['test']].add(r[col])
        assert len(g)==num and all(len(a)==1 for a in g.values())
    for item,(exe,cache,fail) in zip(js('verdict'),[(3,0,0),(0,3,0),(2,1,0),(3,0,0),(2,1,2),(2,1,2),(0,3,0)]):
        nums=dict(re.findall(r'(\w+)=(\d+)',item['out']))
        assert [int(nums.get(k,'0')) for k in ['executed','cached','failed']]==[exe,cache,fail]
    print('PASS',folder,' | Q1, median, Q3, milliseconds')
    table('edits',['mode','tool'],'tool_ms',8)
    table('edits',['mode','tool'],'build_run_ms',8)
    table('timing',['task','name'],'ms',{'mixed':12,'linear':14,'json':10})
    table('condition',['tool'],'ms',12)
    table('logtiming',['name'],'ms',12)
    for k in ['grep','tree']:table(k,['test','tool'],'ms',12)
for path in ('observed','replicate'):audit(Path(path))
if Path('lab/tree.csv').is_file():audit(Path('lab'))
for f in [Path('observed/replay.jsonl'),Path('replay.jsonl')]:
    if not f.exists(): continue
    rec=[json.loads(line) for line in f.read_text().splitlines()]
    result={}
    for key in ['edit_check','edit_dev','help']:
        result[key]=[row['sec'] for row in rec if row['key']==key]
        print(key,stats.median(result[key]),'seconds')
    for row in rec:
        assert row['rc']==0
        if row.get('marker'): assert row['marker'] in row['output']
    print('build + first launch',stats.median(a+b for a,b in zip(result['edit_dev'],result['help'])))
