import json
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
m=json.loads((ROOT / 'content/dsa/judge-candidates.json').read_text(encoding='utf-8'))
by={x['slug']:x['sample'] for x in m['candidates']}
def check(slug, fn):
 s=by[slug]; got=fn(s['stdin']); exp=s['expectedStdout']
 if got!=exp: raise AssertionError(f'{slug}: got {got!r}, expected {exp!r}')
 return slug

def arr1(s):
 t=list(map(int,s.split())); return str(max(t[1:]))+'\n'
def arr2(s):
 t=list(map(int,s.split())); a=t[1:]; u=[]
 for x in a:
  if not u or u[-1]!=x:u.append(x)
 return str(len(u))+'\n'+' '.join(map(str,u))+'\n'
def bs1(s):
 t=list(map(int,s.split())); n,target=t[:2]; a=t[2:]; return str(a.index(target) if target in a else -1)+'\n'
def bs2(s):
 t=list(map(int,s.split())); n,target=t[:2]; a=t[2:]; return str(a.index(target) if target in a else -1)+'\n'
def two_sum(s):
 t=list(map(int,s.split())); n,target=t[:2]; a=t[2:]
 for i in range(n):
  for j in range(i+1,n):
   if a[i]+a[j]==target:return f'{i} {j}\n'
def anagrams(s):
 lines=s.splitlines(); n=int(lines[0]); groups={}
 for w in lines[1:1+n]: groups.setdefault(''.join(sorted(w)),[]).append(w)
 return ''.join(' '.join(v)+'\n' for v in groups.values())
def reverse(s):
 t=list(map(int,s.split())); return ' '.join(map(str,reversed(t[1:])))+'\n'
def cycle(s):
 t=list(map(int,s.split())); n,idx=t[:2]; return ('YES' if idx!=-1 else 'NO')+'\n'
def queue(s):
 lines=s.splitlines(); cap,q=map(int,lines[0].split()); a=[]; out=[]
 for cmd in lines[1:1+q]:
  z=cmd.split(); op=z[0]
  if op=='ENQ':
   if len(a)>=cap:out.append('FULL')
   else:a.append(int(z[1]));out.append('OK')
  elif op=='DEQ':out.append(str(a.pop(0)) if a else 'EMPTY')
  elif op=='FRONT':out.append(str(a[0]) if a else 'EMPTY')
  else:out.append('TRUE' if not a else 'FALSE')
 return '\n'.join(out)+'\n'
def stream(s):
 q=[]; from collections import Counter
 c=Counter(); out=[]
 for ch in s.strip():
  q.append(ch);c[ch]+=1
  out.append(next((x for x in q if c[x]==1),'#'))
 return ' '.join(out)+'\n'
def recsum(s):
 t=list(map(int,s.split())); return str(sum(t[1:]))+'\n'
def subsets(s):
 t=list(map(int,s.split())); n=t[0]; a=t[1:]; out=[]
 for mask in range(1<<n):
  vals=[str(a[i]) for i in range(n) if mask>>i&1];out.append(' '.join(vals) if vals else '-')
 return '\n'.join(out)+'\n'
def window(s):
 t=list(map(int,s.split())); n,k=t[:2]; a=t[2:]; return str(max(sum(a[i:i+k]) for i in range(n-k+1)))+'\n'
def longest(s):
 a=s.rstrip('\n'); last={}; left=best=0
 for i,ch in enumerate(a):
  if ch in last and last[ch]>=left:left=last[ch]+1
  last[ch]=i;best=max(best,i-left+1)
 return str(best)+'\n'
def sort1(s):
 t=list(map(int,s.split())); return ' '.join(map(str,sorted(t[1:])))+'\n'
def sort2(s):
 lines=s.splitlines(); n=int(lines[0]); a=[(int(x.split()[0]),i,x.split()[1]) for i,x in enumerate(lines[1:1+n])];return ' '.join(x[2] for x in sorted(a))+'\n'
def balanced(s):
 st=[]; pairs={')':'(',']':'[','}':'{'}
 for ch in s.rstrip('\n'):
  if ch in '([{':st.append(ch)
  elif ch in pairs:
   if not st or st.pop()!=pairs[ch]:return 'NO\n'
 return ('YES' if not st else 'NO')+'\n'
def nge(s):
 t=list(map(int,s.split())); a=t[1:]; out=[]
 for i,x in enumerate(a):out.append(str(next((y for y in a[i+1:] if y>x),-1)))
 return ' '.join(out)+'\n'
def palindrome(s):
 a=''.join(ch.lower() for ch in s.rstrip('\n') if ch.isalnum());return ('YES' if a==a[::-1] else 'NO')+'\n'
def first_unique(s):
 a=s.rstrip('\n'); return str(next((i for i,ch in enumerate(a) if a.count(ch)==1),-1))+'\n'
def pair(s):
 t=list(map(int,s.split())); n,target=t[:2]; a=t[2:]; return ('YES' if any(a[i]+a[j]==target for i in range(n) for j in range(i+1,n)) else 'NO')+'\n'
def remove(s):
 t=list(map(int,s.split())); n,target=t[:2]; a=[x for x in t[2:] if x!=target];return str(len(a))+'\n'+' '.join(map(str,a))+'\n'
checks=[('arrays-1',arr1),('arrays-2',arr2),('binary-search-1',bs1),('binary-search-2',bs2),('hash-tables-1',two_sum),('hash-tables-2',anagrams),('linked-lists-1',reverse),('linked-lists-2',cycle),('queues-and-deques-1',queue),('queues-and-deques-2',stream),('recursion-1',recsum),('recursion-2',subsets),('sliding-window-1',window),('sliding-window-2',longest),('sorting-fundamentals-1',sort1),('sorting-fundamentals-2',sort2),('stacks-1',balanced),('stacks-2',nge),('strings-1',palindrome),('strings-2',first_unique),('two-pointers-1',pair),('two-pointers-2',remove)]
for slug,fn in checks: check(slug,fn)
print(f'{len(checks)} newly added exercise sample cases matched independent Python reference oracles.')
