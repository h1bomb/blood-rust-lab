"""Recompute the authors' aggregates. Timings are their data, not from this Mac."""
import json,re,statistics as st
from pathlib import Path
src=Path('src/ichor/bench/results_3way.json')
if src.exists():
    d=json.loads(src.read_text())
    coded,libs=d['track1_codegen'],d['track2_stdlib']
    slim=lambda a: [{k:v for k,v in r.items() if k in ['name','ichor_ms','grace_ms','blood_ms','blood_wrap_ms']} for r in a]
    coded,libs=slim(coded),slim(libs)
    (Path('authors.json')).write_text(json.dumps(dict(code=coded,lib=libs),indent=2))
else:
    data=json.loads(Path('observed/authors.json').read_text())
    coded,libs=data['code'],data['lib']
for tasks,competitor,omit in [(coded+libs,'grace',['churn']),(libs,'grace',['churn']),(coded,'blood_wrap',['tail_lcg','vec_sum']),(coded+libs,'blood',['tail_lcg','vec_sum'])]:
    def gm(skip):
        return st.geometric_mean(x[competitor+'_ms']/x['ichor_ms'] for x in tasks if x['name'] not in skip)
    print(len(tasks),competitor,gm([]),'excluding',omit,gm(omit))
# Published Grace x86 table in site/pages/vs_ichor.grace. First pair is Ichor, Grace -O3, in ms.
rows=[(27.03,8.46),(146.10,28.09),(54.73,9.87),(12.03,10.01),(20.51,13.26),(34.30,32.69),(8.76,5.90),(297.60,259.14)]
print('Grace vs Ichor x86',st.geometric_mean(i/g for i,g in rows))
