"""Port of anomalyco/blood apps/bdev/bench/cli/corpus.blood (MIT, see BLOOD-LICENSE.txt).
Compare bgrep and rg using full-byte checks. Run after building lab/bin/bgrep.
"""
import os,random,subprocess as sp,statistics as st,csv,hashlib,time,re
from pathlib import Path
p=Path('log50m.txt')
def digest(b): return hashlib.sha256(b).hexdigest()
def create():
    words='alpha beta gamma delta epsilon zeta eta theta iota kappa lambda mu'.split()
    a,b=7,11
    with p.open('w') as f:
        for i in range(500000):
            a=(a*251+11)%32749
            b=(b*241+7)%32719
            r=a*32719+b
            lvl={0:'ERROR',1:'WARN',2:'DEBUG'}.get(r%20,'INFO')
            f.write(f'2026-12-10T12:{(i//60)%60:02}:{i%60:02}Z level={lvl} svc=svc-{r%32:02} host=node-{r%128:03} req={i:07} ms={r%900+1:03} trace={r:08x} msg={words[r%12]}' + (' NEEDLE_A' if i%997==0 else '')+'\n')
    print(p.stat().st_size,digest(p.read_bytes()),flush=True)
    assert digest(p.read_bytes())=='5cd8bb327d8124c941add4ff761722957628528ea7ac02b142b62b2ff62663a4'
def collect():
    os.environ['BGREP_NO_CACHE']='1'
    os.environ.pop('RIPGREP_CONFIG_PATH',None)
    exe={'bgrep':'bin/bgrep','rg':os.environ.get('RG','rg')}
    for k,path in exe.items():
        print(sp.check_output([path,'--version']).decode().splitlines()[0])
    corpus=p.read_bytes()
    with open('grep.csv','w',newline='') as h:
        w=csv.writer(h); w.writerow(['test','pattern','tool','round','position','ms','bytes','sha256'])
        for label,pat,flags in [('regex_pipe','svc-(0[0-9]|1[0-5]).*ms=[89][0-9]{2}',[]),('regex_count','svc-(0[0-9]|1[0-5]).*ms=[89][0-9]{2}',['-c']),('rare','NEEDLE_A',['-c','-F']),('common','ERROR',['-c','-F']),('error_latency','ERROR.*ms=[89][0-9]{2}',['-c'])]:
            rx=re.compile(pat.encode())
            matched=[line for line in corpus.splitlines(keepends=True) if rx.search(line)]
            expected=(str(len(matched))+'\n').encode() if '-c' in flags else b''.join(matched)
            vals={k:[] for k in exe}
            for r in range(-2,12):
                for pos,k in enumerate(['bgrep','rg'] if r%2==0 else ['rg','bgrep']):
                    cmd=[exe[k],'-j1',*flags,pat,str(p)]
                    t=time.perf_counter_ns()
                    out=sp.check_output(cmd)
                    ms=(time.perf_counter_ns()-t)/1e6
                    assert out==expected,(cmd,len(out),len(expected),out[:80])
                    w.writerow([label,pat,k,r,pos,ms,len(out),digest(out)])
                    if r>=0: vals[k].append(ms)
            h.flush()
            print(label,len(matched),len(expected),{k:st.quantiles(arr,n=4,method='inclusive') for k,arr in vals.items()},flush=True)
if __name__=='__main__': create(); collect()
