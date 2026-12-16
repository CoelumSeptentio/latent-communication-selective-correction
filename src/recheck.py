from pathlib import Path
import csv, collections
import numpy as np
p=Path(__file__).resolve().parents[1]
rows=list(csv.DictReader((p/'data/cases.csv').open()))
d={(r['mode'],r['id']):r for r in rows}
assert len(d)==len(rows)==1344
for m in sorted({r['mode'] for r in rows}):
 a=[r for r in rows if r['mode']==m]; print(m,len(a),sum(int(r['correct']) for r in a))
g=collections.defaultdict(list); mat=np.zeros((2,2),int)
for (m,i),r in d.items():
 if m!='C00': continue
 a=int(r['correct']); b=int(d['C02',i]['correct']); mat[1-a,1-b]+=1; g[r['context']].append(b-a)
assert len(g)==48 and set(map(len,g.values()))=={4}
x=np.array([np.mean(v) for _,v in sorted(g.items())]); rng=np.random.default_rng(42); boot=x[rng.integers(0,len(x),(100000,len(x)))].mean(axis=1)
print(mat); print('gain',x.mean(),'CI',np.quantile(boot,[.025,.975]))
