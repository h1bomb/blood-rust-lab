"""Fresh CLI invocations from lab. RSS via wait4 (Darwin bytes), no shell."""
from pathlib import Path
import csv, subprocess as sp, json, statistics as st, random, os, sys, time, hashlib, platform
P=Path('input.json')
jsonbins={'Blood':['bin/bj'],'Grace':['bin/gj'],'Ichor':['bin/ij'],'Rust-Value':['bin/rj'],'Rust-Ignore':['bin/rj','ignore']}
def one(cmd):
    t=time.perf_counter_ns()
    with sp.Popen(cmd,stdout=sp.PIPE,stderr=sp.DEVNULL) as p:
        _,status,ru=os.wait4(p.pid,0)
        dt=(time.perf_counter_ns()-t)/1e6
        p.returncode=os.waitstatus_to_exitcode(status)
        out=p.stdout.read().strip().decode()
        return p.returncode,out,dt,ru.ru_maxrss/(1048576 if sys.platform=='darwin' else 1024)
def cases():
    good=['[]','[1,2,3]','[0,-0,0.2,1.0,1e2,1E-2,2e+2]','[true,false,null]','[{},[],[1,2]]','[{"id":2,"note":"中文🪶"}]',r'["a\tb","\u4e2d","\uD834\uDD1E"]',' \n [1,\t2]\r\n',r'["\\","\"","\/","\b","\f","\n","\r"]','[{"a":"[{}]","b":{"c":[]}}]','[{"":null},{}]','[1,2,3,4,5,6,7,8,9,10]']
    bad=['[01]','[1.]','[1e+]','[+2]','[.3]','[-]','[1,]','[1 2]','[,1]','[1,,2]','[truee]','[tru]','[1] []','[{}]abc','[{"x":1,}]','[{foo:1}]','[{"a" 0}]','[{"a":}]',r'["\q"]',r'["\u12"]','["a\nb"]','["a\tb"]','[/*ok*/1]','[null','[false,{}']
    with open('cases.csv','w',encoding='utf-8',newline='') as h:
        w=csv.writer(h); w.writerow(['case','input_json_string','want']+list(jsonbins))
        for idx,v in enumerate(good+bad):
            P.write_text(v,encoding='utf-8')
            try: want=str(len(json.loads(v)))
            except ValueError: want='reject'
            assert (want!='reject')==(idx<len(good))
            row=[idx+1,json.dumps(v,ensure_ascii=False),want]
            for k,cmd in jsonbins.items():
                rc,out,_,_=one(cmd)
                row.append(out if rc==0 else 'reject' if rc>0 else 'signal'+str(-rc))
            w.writerow(row)
            if set(row[3:])!={want}: print('difference:',row)
def data():
    rng=random.Random(30122026)
    with P.open('w',encoding='utf-8') as f:
        f.write('[')
        for i in range(100000):
            if i: f.write(',')
            f.write(json.dumps(dict(id=i,score=rng.randrange(10000),ok=i%7!=0,tag='event-'+str(i%43),note='收到' if i%31==0 else 'ok'),ensure_ascii=False,separators=(',',':')))
        f.write(']')
    print(P.stat().st_size,hashlib.sha256(P.read_bytes()).hexdigest())
    assert len(json.loads(P.read_bytes()))==100000
def perf():
    data()
    with open('timing.csv','w',newline='') as f,open('perf.csv','w',newline='') as g:
        w=csv.writer(f); w.writerow('task,round,position,name,ms,rss_MiB,bytes,out'.split(','))
        q=csv.writer(g); q.writerow('task,name,n,median_ms,q1_ms,q3_ms,median_rss_MiB,bytes'.split(','))
        for job,want in [('linear','1042931114'),('mixed','484356662'),('json','100000')]:
            jobs={'Rust':'r','Blood':'b','Blood-wrap':'wrap','Grace':'g','Ichor':'i','Ichor-off':'off'}
            if job=='linear': jobs['Rust-jump']='jump'
            commands={k:['bin/'+v+job] for k,v in jobs.items()} if job!='json' else jsonbins
            keys=list(commands)
            n=len(keys)
            vals={k:[] for k in keys}
            for r in range(-2,2*n):
                order=keys if r<n else list(reversed(keys))
                order=order[r%n:]+order[:r%n]
                for pos,k in enumerate(order):
                    cmd=commands[k]
                    rc,out,t,m=one(cmd)
                    if rc or out!=want: raise RuntimeError((job,r,k,rc,out))
                    size=Path(cmd[0]).stat().st_size
                    w.writerow([job,r,pos,k,t,m,size,out])
                    if r>=0: vals[k].append((t,m))
                f.flush()
            for k in keys:
                times,rss=zip(*vals[k])
                qs=st.quantiles(times,n=4,method='inclusive')
                row=[job,k,len(times),*map(lambda a:round(a,4),(qs[1],qs[0],qs[2],st.median(rss))),Path(commands[k][0]).stat().st_size]
                q.writerow(row); print(row,flush=True)
if __name__=='__main__':
    if 'perf' not in sys.argv: cases()
    if 'cases' not in sys.argv: perf()
