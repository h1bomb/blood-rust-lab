"""Follow-up to linear task. Same source except stop comparison; nonnegative domain."""
from make import L,W,build
from runtime import one
import csv,statistics as st,subprocess as sp
jobs={}
for k,lang in [('g','grace'),('i','ichor')]:
    p=L/('le.'+lang)
    ref=(L/('linear.'+lang)).read_text()
    assert ref.count('n == 0')==1
    p.write_text(ref.replace('n == 0','n <= 0'))
    build(k,W/'src'/lang,p,k+'le')
    if k=='g':
        for name in ['linear','le']:
            sp.run(['grace','build',str(L/(name+'.grace')),'--release','--emit-ir','-o',str(L/'bin'/('g'+name+'.ll'))],cwd=W/'src/grace',check=True)
    for name in ['linear','le']: jobs[lang+'-'+name]=['bin/'+k+name]
vals={k:[] for k in jobs}
with open('condition.csv','w',newline='') as h:
    writer=csv.writer(h);writer.writerow(['round','position','tool','ms','out'])
    for r in range(-2,12):
        keys=list(jobs) if (r//4)%2==0 else list(reversed(jobs))
        for pos,k in enumerate(keys[r%4:]+keys[:r%4]):
            rc,out,t,_=one(jobs[k])
            assert rc==0 and out=='1042931114'
            writer.writerow([r,pos,k,t,out])
            if r>=0: vals[k].append(t)
for k,arr in vals.items(): print(k,st.quantiles(arr,n=4,method='inclusive'))
