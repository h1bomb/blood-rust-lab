"""Small positive and negative checks of the documented move rule. No binary execution."""
from pathlib import Path
import tempfile, os, subprocess as sp, json
from make import L,W
cases={'Rust':"""fn consume(x: Vec<i64>) -> usize { x.len() }
fn main() {
    let v: Vec<i64> = Vec::with_capacity(2);
    let n=consume(v);
    println!("{}", READ);
}
""",'Blood':"""namespace lab
fn consume(move xs: Vec<i64>) -> u64 { xs.len() }
pub fn main() -> u8 {
    let v: Vec<i64> = Vec.with_capacity<i64>(2)
    let n = consume(move v)
    assert READ == 0
    0
}
""",'Grace':"""fn consume(take xs: Vec[i64]) -> i64 { xs.len() }
pub fn main() -> i64 {
    var v: Vec[i64] = Vec.with_capacity(2)
    let n = consume(take v)
    println(READ)
    0
}
""",'Ichor':"""fn consume(xs: Vec[i64]) -> i64 { xs.len() }
pub fn main() -> i64 {
    var v: Vec[i64] = Vec.with_capacity(2)
    let n = consume(take v)
    println(READ)
    0
}
"""}
results=[]
for tool,body in cases.items():
    with tempfile.TemporaryDirectory(dir=L) as folder:
        d=Path(folder)
        k=tool.lower()
        f=d/('main.'+('rs' if k=='rust' else k))
        if k=='blood':
            (d/'package.blood').write_text('Package { name: "lab", entry: "lab.main" }\n')
        cwd=W/'src'/k if k in ['ichor','grace'] else d
        cmd=[os.environ['RUSTC'],'--emit=metadata',str(f)] if k=='rust' else ['blood','check'] if k=='blood' else [k,'check',str(f)]
        for label,read in [('valid','n'),('moved','v.len()')]:
            f.write_text(body.replace('READ',read))
            r=sp.run(cmd,cwd=cwd,capture_output=True,timeout=30)
            msg=(r.stdout+r.stderr).decode().replace(folder,'$CASE').replace(str(W),'$WORK')
            print(tool,label,r.returncode,msg[:300])
            results.append(dict(tool=tool,test=label,src=f.read_text(),exit=r.returncode,diagnostic=msg))
Path('moves.json').write_text(json.dumps(results,indent=2,ensure_ascii=False))
