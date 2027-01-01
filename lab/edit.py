"""One-file workload. Same calls, one function body changed. Builds exercised."""
import pathlib as p, os, subprocess as s, statistics as st, csv, time, sys, tempfile
n=256
root=p.Path.cwd()
def source(k,change):
    rust=k=='Rust'
    prefix='namespace lab\n' if k=='Blood' else ''
    funcs=''.join('fn item%d(x: i64) -> i64 { x + %d }\n'%(i,i+change if i==0 else i) for i in range(n))
    if rust: head='fn main() {\n    let mut total=0i64;\n'
    elif k=='Blood': head='pub fn main() -> u8 needs { std.sys.Stdio } fails { std.sys.IoError } {\n    let total: i64 = 0\n'
    else: head='pub fn main() -> i64 {\n    var total: i64 = 0\n'
    body=''.join('    total += item%d(7)%s\n'%(i,';' if rust else '') for i in range(n))
    if rust: foot='    println!("{total}");\n}\n'
    elif k=='Blood': foot='    std.sys.Stdio.write_out("${total}\\n")?\n    0\n}\n'
    else: foot='    println(total)\n    0\n}\n'
    return prefix+funcs+head+body+foot
class Lab:
    def __init__(self,k,base):
        self.k=k
        self.d=base/k
        self.d.mkdir()
        self.cwd=self.d
        self.bin=self.d/'result'
        if k=='Rust':
            self.f=self.d/'main.rs'
            (self.d/'Cargo.toml').write_text('[package]\nname="editlab"\nversion="0.1.0"\nedition="2024"\n[[bin]]\nname="editlab"\npath="main.rs"\n')
            self.check=[os.environ['CARGO'],'check','--offline']
            self.build=[os.environ['CARGO'],'build','--offline']
            self.bin=self.d/'target/debug/editlab'
        elif k=='Blood':
            self.f=self.d/'main.blood'
            (self.d/'package.blood').write_text('Package { name: "lab", entry: "lab.main" }\n')
            self.check=['blood','check']
            self.build=['blood','build','--dev','-o',str(self.bin)]
        else:
            tool=k.lower()
            self.f=self.d/('main.'+tool)
            self.cwd=root.parent/'src'/tool
            self.check=[tool,'check',str(self.f)]
            self.build=[tool,'build',str(self.f),'--dev','-o',str(self.bin)]
    def test(self,i,mode):
        self.f.write_text(source(self.k,i))
        cmd=self.check if mode=='check' else self.build
        begin=time.perf_counter_ns()
        v=s.run(cmd,cwd=self.cwd,capture_output=True,timeout=60)
        m1=time.perf_counter_ns()
        if v.returncode: raise RuntimeError((cmd,v.stdout[:800],v.stderr[:1000]))
        if mode=='check': return [(m1-begin)/1e6,'','']
        x=s.run([self.bin],cwd=self.d,capture_output=True,check=True,timeout=20)
        m2=time.perf_counter_ns()
        assert int(x.stdout)==n*7+n*(n-1)//2+i,(x.stdout,i,self.k)
        return [(m1-begin)/1e6,(m2-begin)/1e6,int(x.stdout)]
def run(base):
    jobs=[Lab(k,base) for k in ('Rust','Blood','Grace','Ichor')]
    probe='probe' in sys.argv
    with open('probe.csv' if probe else 'edits.csv','w',newline='') as h:
        w=csv.writer(h); w.writerow(['mode','round','tool','change','tool_ms','build_run_ms','verified'])
        for mode,offset in [('check',10),('dev',100)]:
            times={j.k:[] for j in jobs}
            for r in range(-1,1 if probe else 8):
                order=jobs if r<4 else list(reversed(jobs))
                for j in order[r%4:]+order[:r%4]:
                    a=j.test(offset+r,mode)
                    w.writerow([mode,r,j.k,offset+r,*a]); h.flush()
                    if r>=0: times[j.k].append(a[0 if mode=='check' else 1])
            print(mode,[(k,round(st.median(arr),3)) for k,arr in times.items()],flush=True)
if __name__=='__main__':
    with tempfile.TemporaryDirectory(dir=root) as d: run(p.Path(d))
