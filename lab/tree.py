"""One real source tree. No per-file result cache. Compare complete file sets."""
import os,subprocess as sp,statistics as st,csv,hashlib,time,re
from pathlib import Path
p=Path('../src/blood-tree/compiler')
os.environ['BGREP_NO_CACHE']='1'
os.environ.pop('RIPGREP_CONFIG_PATH',None)
exe={'bgrep':'bin/bgrep','rg':os.environ.get('RG','rg')}
files={str(x).encode():x.read_bytes() for x in p.rglob('*.blood') if x.is_file()}
print(len(files),sum(map(len,files.values())))
with open('tree.csv','w',newline='') as h:
    w=csv.writer(h); w.writerow(['test','pattern','tool','round','position','ms','matches','sha256_sorted'])
    for label,pat,flags in [('fn','pub fn ',['-F']),('borrow','use_after_move',['-F']),('fs',r'needs *\{[^}\n]*std\.sys\.Fs',[])]:
        rx=re.compile(re.escape(pat.encode()) if flags else pat.encode())
        expected=sorted(f for f,b in files.items() if rx.search(b))
        vals={k:[] for k in exe}
        for r in range(-2,12):
            for pos,k in enumerate(['bgrep','rg'] if r%2==0 else ['rg','bgrep']):
                cmd=[exe[k],'-j1','--no-ignore','--hidden','-g','*.blood','-l',*flags,pat,str(p)]
                t=time.perf_counter_ns()
                out=sp.check_output(cmd)
                ms=(time.perf_counter_ns()-t)/1e6
                rows=sorted(out.splitlines())
                assert rows==expected,(cmd,len(rows),len(expected),rows[:2],expected[:2])
                w.writerow([label,pat,k,r,pos,ms,len(rows),hashlib.sha256(b'\n'.join(rows)).hexdigest()])
                if r>=0: vals[k].append(ms)
        h.flush()
        print(label,len(expected),{k:st.quantiles(arr,n=4,method='inclusive') for k,arr in vals.items()},flush=True)
