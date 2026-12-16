import sys, tarfile, hashlib, json, pathlib, collections, csv
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=pathlib.Path(sys.argv[1]); out=pathlib.Path(sys.argv[2]) if len(sys.argv)>2 else pathlib.Path(__file__).parent
out.mkdir(parents=True,exist_ok=True)
with tarfile.open(p) as t:
 def read(name): return t.extractfile('PAPER01_RUNTIME_EVIDENCE/'+name).read()
 def js(name): return json.loads(read(name))
 checks=read('SHA256SUMS.txt').decode().splitlines()
 for line in checks:
  h,n=line.split(maxsplit=1); assert hashlib.sha256(read(n.strip().removeprefix('./'))).hexdigest()==h,n
 gold=js('LATENT05B/fixtures/gold.json'); rows=[json.loads(l) for l in read('F2/f2_original/cycle_receipts.jsonl').splitlines()]; ref=js('LATENT05B/LOCAL_REPLAY.json')
 remote=js('LATENT05B/evidence/remote_audit/live_20261130T203636Z_summary.json')
 live=js('F2/f2_live_20261206T214332Z/verification.json')
D={}; cases=[]; metrics=[]
for r in rows:
 k=(r['mode'],r['id']); assert k not in D; g=gold[r['id']]; e=r['events']; a=dict(mode=k[0],id=k[1],context=g['context_id'],correct=int(r['decision']==g['target']),closed=int(r['closed']),payload=sum(x['payload_bytes'] for x in e),wire=sum(x['request_bytes']+x['ack_bytes'] for x in e),requests=len(e),rtt=sum(x['roundtrip_ms'] for x in e),origin=r['encoder_origin']); D[k]=a; cases.append(a)
for m in sorted(ref):
 a=[v for (mode,i),v in D.items() if mode==m]; assert {v['id'] for v in a}==set(gold); n=len(a); c=sum(v['correct'] for v in a); assert c==ref[m]['correct']; metrics.append(dict(mode=m,n=n,correct=c,accuracy=c/n,closed=sum(v['closed'] for v in a),false_close=sum(v['closed'] and not v['correct'] for v in a),payload=np.mean([v['payload'] for v in a]),wire=np.mean([v['wire'] for v in a]),requests=np.mean([v['requests'] for v in a]),local_rtt_ms=np.median([v['rtt'] for v in a]),remote_rtt_ms=remote.get(m,{}).get('median_cycle_rtt_ms')))
mat=np.zeros((2,2),int); groups=collections.defaultdict(list)
for i,g in gold.items():
 a=D['C00',i]['correct']; b=D['C02',i]['correct']; mat[1-a,1-b]+=1; groups[g['context_id']].append(b-a)
assert set(map(len,groups.values()))=={4}; delta=np.array([np.mean(v) for _,v in sorted(groups.items())]); rng=np.random.default_rng(42); boot=delta[rng.integers(0,len(delta),(100000,len(delta)))].mean(axis=1); ci=np.quantile(boot,[.025,.975]);
for name,data in [('cases',cases),('metrics',metrics)]:
 with (out/(name+'.csv')).open('w',newline='') as f: w=csv.DictWriter(f,fieldnames=data[0]); w.writeheader(); w.writerows(data)
result=dict(checks=len(checks),archive_sha256=hashlib.sha256(p.read_bytes()).hexdigest(),contexts=len(groups),matrix=mat.tolist(),delta=float(delta.mean()),ci=ci.tolist(),metrics=metrics,live={k:v for k,v in live.items() if not isinstance(v,(list,dict))}); (out/'results.json').write_text(json.dumps(result,indent=2)); print(json.dumps(result,indent=2))
plt.figure(figsize=(7,3.8)); plt.bar([v['mode'] for v in metrics],[100*v['accuracy'] for v in metrics]); plt.ylim(0,108); plt.ylabel('Accuracy (%)'); plt.tight_layout(); plt.savefig(out/'accuracy.png',dpi=300); plt.savefig(out/'accuracy.svg'); plt.close()
plt.figure(figsize=(4.5,4)); plt.imshow(mat,cmap='Blues'); plt.xticks([0,1],['Correct','Error']); plt.yticks([0,1],['Correct','Error']); plt.xlabel('After correction'); plt.ylabel('Before correction');
for i in range(2):
 for j in range(2): plt.text(j,i,str(mat[i,j]),ha='center',va='center',color='white' if mat[i,j]>80 else 'black')
plt.tight_layout(); plt.savefig(out/'transitions.png',dpi=300); plt.savefig(out/'transitions.svg'); plt.close()
plt.figure(figsize=(6,4)); plt.scatter([v['wire'] for v in metrics],[100*v['accuracy'] for v in metrics]);
for v in metrics: plt.annotate(v['mode'],(v['wire'],100*v['accuracy']),xytext=(4,4),textcoords='offset points')
plt.xlabel('Mean request + ACK bytes'); plt.ylabel('Accuracy (%)'); plt.ylim(60,108); plt.tight_layout(); plt.savefig(out/'cost.png',dpi=300); plt.savefig(out/'cost.svg'); plt.close()
