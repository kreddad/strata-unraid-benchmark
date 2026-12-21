import itertools as it, random, json, re, sys, time, urllib.request, collections
from pathlib import Path

def problems():
 for seed in range(4):
  rng=random.Random(713+seed)
  jobs=[(rng.randrange(1,6),rng.randrange(5,20),rng.randrange(1,6)) for _ in range(6)]
  def cost(order):
   t=s=0
   for i in order:
    d,b,w=jobs[i];t+=d;s+=w*max(0,t-b)
   return s
  yield 'schedule',f'One machine starts at 0. All jobs ready; no preemption. Jobs (duration,deadline,weight)={jobs}. Minimum sum of weight times positive lateness?',min(map(cost,it.permutations(range(6))))
  n=8+seed
  yield 'count',f'How many labeled binary strings length {n} have no adjacent ones including across the ends, and represent a multiple of 3? Include leading zeros and zero.',sum(i%3==0 and not i&(i>>1) and not (i&1 and i>>(n-1)) for i in range(2**n))
  a=[rng.randrange(-9,10) for _ in range(12)]
  yield 'algorithm',f'For {a} choose exactly four indices, none adjacent. Maximize sum of selected entries minus absolute difference of the first and last selected entries. Return optimal value.',max(sum(a[k] for k in p)-abs(a[p[0]]-a[p[-1]]) for p in it.combinations(range(12),4) if all(y>x+1 for x,y in zip(p,p[1:])))
  k=seed+4
  yield 'probability',f'Roll four independent fair six-sided dice. Given their sum is {k+8}, what is probability in reduced form that exactly one die shows {k-1}? Return numerator plus denominator.',dice(k)
  edges=[(i,j,rng.randint(1,9)) for i in range(6) for j in range(i+1,6) if j==i+1 or rng.random()<.6]
  yield 'network',f'Directed edges (from,to,capacity)={edges}. Maximum feasible flow from node 0 to 5 with conservation at intermediate nodes?',min(sum(c for i,j,c in edges if i in S and j not in S) for S in ({0}|set(p) for n in range(5) for p in it.combinations(range(1,5),n)))
  yield 'arabic',f'كم عدد الأعداد الصحيحة من 1 إلى {120+k} التي تقبل القسمة على اثنين بالضبط من الأعداد 2 و3 و5 و7؟',sum(sum(i%j==0 for j in (2,3,5,7))==2 for i in range(1,121+k))

def dice(k):
 from fractions import Fraction
 r=[x for x in it.product(range(1,7),repeat=4) if sum(x)==k+8];p=Fraction(sum(x.count(k-1)==1 for x in r),len(r));return p.numerator+p.denominator

def grade(s,n):
 s=s.strip();m=re.search(r'(?:^|\n)\s*(?:\*\*)?(?:FINAL:\s*)?(-?\d+)(?:\*\*)?\s*$',s,re.I)
 return bool(m and int(m[1])==n),s==f'FINAL: {n}'

def ask(messages,mode,limit):
 data=dict(model=model,messages=messages,temperature=0,max_tokens=limit,stream=False,chat_template_kwargs={'enable_thinking':mode})
 start=time.monotonic()
 with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18100/v1/chat/completions',json.dumps(data).encode(),{'Content-Type':'application/json'}),timeout=360) as f:r=json.load(f)
 c=r['choices'][0];m=c['message'];u=r['usage'];return dict(text=m.get('content') or '',finish=c['finish_reason'],tokens=u['completion_tokens'],seconds=round(time.monotonic()-start,2),reasoning_observed=bool(m.get('reasoning_content') or m.get('reasoning') or '<think>' in (m.get('content') or '') or (u.get('completion_tokens_details') or {}).get('reasoning_tokens')))

if __name__=='__main__':
 bank=list(problems())
 if sys.argv[1]=='check':
  assert len(bank)==len(set(q for _,q,_ in bank))==24 and all(isinstance(n,int) for _,_,n in bank)
  assert grade('**17**',17)==(True,False) and grade('FINAL: 17',17)==(True,True) and not grade('FINAL: 117',17)[0] and not grade('17 or 19',17)[0]
  print(collections.Counter(c for c,q,n in bank));sys.exit()
 model=sys.argv[1];out=Path('/out');history=[dict(role='user',content='Remember the project code KITE-427. Reply only OK.')]
 for i,q in enumerate(['','What is the exact project code? Reply only with the code.','Return just the numeric part of that code.']):
  if q:history.append(dict(role='user',content=q))
  response=ask(history,False,128);s=response['text'].strip();assert response['finish']=='stop' and s;print('CHAT',i,s.strip('*. `')==['OK','KITE-427','427'][i],flush=True);history.append(dict(role='assistant',content=s))
 print('Three-turn chat completed',flush=True)
 for mode in (False,True):
  rows=[]
  for i,(cat,q,n) in enumerate(bank):
   p=out/f'{int(mode)}-{i}.json'
   if not p.exists():
    r=ask([dict(role='user',content=q+' End with a separate line FINAL: <integer> using decimal digits.')],mode,2048)
    ok,strict=grade(r['text'],n);r.update(category=cat,expected=n,prompt=q,correct=ok and r['finish']=='stop',strict=strict,requested_thinking=mode)
    with p.open('x') as f:json.dump(r,f)
   rows.append(json.loads(p.read_text()));print(mode,i,cat,rows[-1]['correct'],flush=True)
  print('SUMMARY',model,mode,len(rows),{k:sum(r[k] for r in rows) for k in ('correct','strict','reasoning_observed')},flush=True)
