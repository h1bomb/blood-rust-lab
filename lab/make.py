"""Run inside lab. Build JSON and integer task binaries."""
from pathlib import Path
import os,subprocess as sp,shutil
L=Path.cwd()
W=L.parent
bin=L/'bin'
bin.mkdir(exist_ok=True)
def build(lang,folder,file,target,extra=()):
    out=str(bin/target)
    if lang=='i': cmd=['ichor','build','--release',*extra,str(file),'-o',out]
    if lang=='g': cmd=['grace','build',str(file),'--release',*extra,'-o',out]
    if lang=='b': cmd=['blood','build','--release','-o',out]
    if lang=='r': cmd=[os.environ['RUSTC'],str(file),'-O','-o',out]
    sp.run(cmd,check=True,cwd=folder,timeout=100)
def bdir(name):
    folder=L/name
    folder.mkdir(exist_ok=True)
    (folder/'package.blood').write_text('Package { name: "lab", entry: "lab.main" }\n')
    return folder
def inventory():
    build('i',W/'src/ichor',L/'read.ichor','ij')
    build('g',W/'src/grace',L/'read.grace','gj')
    build('b',L/'bl',None,'bj')
    sp.run([os.environ['CARGO'],'build','--release','--offline','--locked'],cwd=L/'rs',check=True)
    shutil.copy(L/'rs/target/release/jsonlab',bin/'rj')
def lcg():
    for tag in ('linear','mixed'):
        expr='(x * 1103515245 + 12345) & 2147483647' if tag=='linear' else '((x * 1103515245 + 12345) ^ (x >> 8)) & 2147483647'
        for key in 'ig':
            p=L/(tag+('.ichor' if key=='i' else '.grace'))
            p.write_text("""fn advance(n: i64, x: i64) -> i64 {
    if n == 0 { return x }
    become advance(n - 1, EXPR)
}
pub fn main() -> i64 {
    println(advance(50_000_000, 42))
    0
}
""".replace('EXPR',expr))
            root=W/('src/ichor' if key=='i' else 'src/grace')
            build(key,root,p,key+tag)
            if key=='i': build('i',root,p,'off'+tag,['--no-alg-opt'])
        b="""namespace lab
ATTRpub fn advance(count: i64, seed: i64) -> i64 {
    loop (n: i64 = count, x: i64 = seed) {
        if n == 0 { break x }
        continue(n - 1, EXPR)
    }
}
pub fn main() -> u8 needs { std.sys.Stdio } fails { std.sys.IoError } {
    let v = advance(50_000_000, 42)
    std.sys.Stdio.write_out("${v}\\n")?
    0
}
""".replace('EXPR',expr)
        for key in ('b','wrap'):
            folder=bdir(key+tag)
            (folder/'main.blood').write_text(b.replace('ATTR','@overflow(wrap)\n' if key=='wrap' else ''))
            build('b',folder,None,key+tag)
        p=L/(tag+'.rs')
        p.write_text('fn main() { let mut x=42i64; for _ in 0..50_000_000 {x = '+expr+';} println!("{x}"); }\n')
        build('r',L,p,'r'+tag)
    build('r',L,L/'jump.rs','jumplinear')
if __name__=='__main__': inventory(); lcg()
