"""Run from work/ containing src/blood-tree and Blood v0.0.26 on PATH."""
import pathlib as p, subprocess as s, time, json, os, shutil
root=p.Path.cwd()
tree=root/'src/blood-tree'
d=root/'blood-subset'
d.mkdir(exist_ok=False)
shutil.copy(tree/'package.blood',d)
members=[l.strip() for l in (tree/'tools/bootstrap-members.txt').read_text().splitlines() if l.strip() and not l.startswith('#')]
for k in members: shutil.copytree(tree/k,d/k)
(d/'workspace.blood').write_text('Workspace { members: '+json.dumps(members)+' }\n')
f=d/'compiler/drive/cli_parse.blood'
src=f.read_text()
assert src.count('New to Blood? Run')==1
log=root/'blood-loop.jsonl'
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
    run('stage',['blood','load','--stage-only','.'])
    run('initial_check',check)
    run('initial_dev',build)
    run('help',['../blood-s1','--help'],'New to Blood? Run')
    for i in range(7):
        f.write_text(src.replace('New to Blood? Run',f'New to Blood? C{i} Run'))
        run('edit_check',check)
    for i in range(3):
        m=f'New to Blood? B{i} Run'
        f.write_text(src.replace('New to Blood? Run',m))
        run('edit_dev',build)
        run('help',['../blood-s1','--help'],m)
finally:
    f.write_text(src)
