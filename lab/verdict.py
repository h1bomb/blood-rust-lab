from pathlib import Path
import subprocess as sp, os, json, time, tempfile
base=Path.cwd()
with tempfile.TemporaryDirectory(dir=base) as d:
    p=Path(d)
    (p/'package.blood').write_text('Package { name: "lab" }\n')
    src="""namespace lab
fn base_price(x: i64) -> i64 { x + 2 }
fn double(x: i64) -> i64 { x * 2 }
test "short order" { assert base_price(1) == 3 }
test "long order" { assert base_price(3) == 5 }
test "unrelated" { assert double(2) == 4 }
"""
    logs=[]
    for step,body in [('initial',src),('warm',src),('equivalent',src.replace('x + 2','2 + x')),('force',src.replace('x + 2','2 + x')),('wrong',src.replace('x + 2','x + 3')),('wrong_again',src.replace('x + 2','x + 3')),('restore',src)]:
        f=p/'main.blood'
        if not f.exists() or f.read_text()!=body: f.write_text(body)
        env=os.environ.copy()
        env.pop('BLOOD_NO_VERDICT_CACHE',None)
        if step=='force': env['BLOOD_NO_VERDICT_CACHE']='1'
        t=time.perf_counter()
        v=sp.run(['blood','test'],capture_output=True,env=env,cwd=d,timeout=30)
        logs.append(dict(step=step,body=body.splitlines()[1],rc=v.returncode,ms=round(1000*(time.perf_counter()-t),3),out=(v.stdout+v.stderr).decode().replace(str(p),'$LAB')))
        print(step,logs[-1]['out'][:420])
    Path('verdict.json').write_text(json.dumps(logs,ensure_ascii=False,indent=2))
