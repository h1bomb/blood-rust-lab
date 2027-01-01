"""Run from work/ containing src/blood-tree and Blood v0.0.26 on PATH."""
import pathlib as p, subprocess as s, time, json, os, shutil
root=p.Path.cwd()
tree=root/'src/blood-tree'
d=root/'blood-subset'
f=d/'compiler/drive/cli_parse.blood'
src=f.read_text()
assert src.count('New to Blood? Run')==1
log=root/'replay.jsonl'
log.write_text('')
def run(key,args,marker=None):
    t=time.perf_counter_ns()
    v=s.run(args,cwd=d,capture_output=True,timeout=420)
    sec=(time.perf_counter_ns()-t)/1e9
    msg=(v.stdout+v.stderr).decode(errors='replace').replace(str(root),'$WORK')
    row=dict(key=key,sec=sec,args=args,rc=v.returncode,output=msg[:1250],marker=marker)
    print(key,round(sec,4),msg[:160],flush=True)
    with log.open('a') as h: h.write(json.dumps(row)+'\n')
    assert v.returncode==0
    if marker: assert marker in msg
check=['blood','check','compiler/drive/cli_parse.blood']
build=['blood','build','--dev','blood.drive.main','-o','../blood-s1']
try:
    run('seed',['blood','--version'])
    for i in range(7):
        f.write_text(src.replace('New to Blood? Run',f'New to Blood? D{i} Run'))
        run('edit_check',check)
    for i in range(3):
        m=f'New to Blood? E{i} Run'
        f.write_text(src.replace('New to Blood? Run',m))
        run('edit_dev',build)
        run('help',['../blood-s1','--help'],m)
finally:
    f.write_text(src)
