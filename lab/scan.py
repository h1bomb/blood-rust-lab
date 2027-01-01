"""Log CLI in four languages, same predicate, compare to Python splitlines."""
import random,hashlib,statistics as st,csv,sys
from pathlib import Path
from runtime import one
from make import L,W,build,bdir
def compile_all():
    stmt="""    while i < n {
        if i == start && i + 6 <= n {
            if OK {
                hits += 1
                total += line
            }
        }
        if GET(i) == 10 {
            line += 1
            start = i + 1
        }
        i += 1
    }
"""
    for k in 'big':
        get='data[IDX]' if k=='b' else 'str.byte_at(data, IDX)'
        ok=' && '.join(get.replace('IDX',f'i + {j}')+' == '+str(c) for j,c in enumerate(b'ERROR '))
        loop=stmt.replace('OK',ok).replace('GET(i)',get.replace('IDX','i'))
        decl=''.join('    '+('let '+x+': u64' if k=='b' else 'var '+x+': i64')+' = '+str(int(x=='line'))+'\n' for x in ['i','start','line','hits','total'])
        if k=='b':
            dst=bdir('bscan')
            (dst/'main.blood').write_text("""namespace lab
pub fn main() -> u8 needs { std.sys.Stdio, std.sys.Fs } fails { std.sys.IoError } {
    let buf: std.bytes.Bytes = std.bytes.Bytes.new()
    std.sys.Fs.read_into("events.log", mut buf)?
    let data = buf.view_of()
    let n = data.len()
"""+decl+loop+'''    std.sys.Stdio.write_out("${hits}\\n${total}\\n")?
    0
}
''')
            build(k,dst,None,k+'scan')
        else:
            tool='grace' if k=='g' else 'ichor'
            src=L/('scan.'+tool)
            src.write_text("""use std.fs
use std.str
pub fn main() -> i64 with fs.Read {
    let data = fs.read_text("events.log")
    let n = str.len(data)
"""+decl+loop+"""    println(hits)
    println(total)
    0
}
""")
            build(k,W/'src'/tool,src,k+'scan')
    build('r',L,L/'scan.rs','rscan')
jobs={'Rust':'r','Blood':'b','Grace':'g','Ichor':'i'}
def check_and_run():
    p=Path('events.log')
    rng=random.Random(14159)
    for f in [b'',b'ERROR ',b'ERROR',b'\nERROR aa\r\n\nERROR x',b'INFO ERROR \nERROR\tno\nERROR YES\n', 'INFO 非ASCII\nERROR 测试'.encode(),b'ERROR ERROR ERROR\nERROR 2\nERR',None]:
        if f is None:
            with p.open('wb') as h:
                for i in range(600000):
                    label=rng.choice(['INFO','INFO','INFO','DEBUG','WARN','ERROR','INFO'])
                    h.write(f'{label} t={i} GET /api/items/{rng.randrange(10000)} elapsed={rng.randrange(1000)}ms note=ERROR sample\n'.encode())
            f=p.read_bytes()
            print(len(f),hashlib.sha256(f).hexdigest())
        else: p.write_bytes(f)
        line_nums=[i for i,row in enumerate(f.split(b'\n'),1) if row.startswith(b'ERROR ')]
        want=f'{len(line_nums)}\n{sum(line_nums)}'
        for k,v in jobs.items():
            rc,out,t,m=one(['bin/'+v+'scan'])
            assert rc==0 and out==want,(k,rc,out,want)
        print('pass',len(f),want.replace('\n',' / '),flush=True)
    by={k:[] for k in jobs}
    with open('logtiming.csv','w',newline='') as h:
        w=csv.writer(h); w.writerow(['round','position','name','ms','rss_MiB','out'])
        for r in range(-2,12):
            order=list(jobs) if (r//4)%2==0 else list(reversed(jobs))
            for pos,k in enumerate(order[r%4:]+order[:r%4]):
                rc,out,t,m=one(['bin/'+jobs[k]+'scan'])
                assert rc==0 and out==want
                w.writerow([r,pos,k,t,m,out.replace('\n','/')])
                if r>=0: by[k].append((t,m))
    for k,items in by.items():
        ts,ms=zip(*items)
        print(k,st.quantiles(ts,n=4,method='inclusive'),st.median(ms))
if __name__=='__main__':
    if 'run' not in sys.argv: compile_all()
    if 'build' not in sys.argv: check_and_run()
