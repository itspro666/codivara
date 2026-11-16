#!/usr/bin/env python3
"""Verify all DSA judge-candidate sample I/O with independent Python oracles.

These pure reference implementations are verification aids, not executable
submissions and not evidence that a sandboxed production runner is ready.
Every source record and expected output remains DRAFT pending review.
"""
from __future__ import annotations

import heapq
import json
from collections import Counter, deque
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "content/dsa/judge-candidates.json"


def norm(text: str) -> str:
    text = text.replace("\r\n", "\n").replace("\r", "\n")
    lines = [line.rstrip() for line in text.split("\n")]
    result = "\n".join(lines)
    return result.rstrip("\n")


def ints(s: str) -> list[int]:
    return [int(x) for x in s.split()]


def graph_tokens(s: str, weighted: bool = False):
    t = ints(s)
    n, m = t[:2]
    width = 3 if weighted else 2
    edges = [tuple(t[2 + i * width: 2 + (i + 1) * width]) for i in range(m)]
    return n, edges, t[2 + m * width:]


def parse_tree(tokens: list[str]):
    """Parse conventional compact level-order tokens, where # has no children."""
    if not tokens or tokens[0] == "#":
        return []
    nodes = [{"v": int(tokens[0]), "l": None, "r": None}]
    q = deque([0])
    pos = 1
    while q and pos < len(tokens):
        parent = q.popleft()
        for side in ("l", "r"):
            if pos >= len(tokens):
                break
            token = tokens[pos]
            pos += 1
            if token != "#":
                idx = len(nodes)
                nodes.append({"v": int(token), "l": None, "r": None})
                nodes[parent][side] = idx
                q.append(idx)
    if pos < len(tokens):
        raise ValueError("tree input has unreachable trailing node tokens")
    return nodes


def tree_tokens_after_n(s: str):
    lines = s.splitlines()
    if not lines:
        return []
    n = int(lines[0].strip())
    tokens = lines[1].split() if len(lines) > 1 else []
    if len(tokens) != n:
        raise ValueError(f"tree declares {n} tokens but provides {len(tokens)}")
    return tokens


def run(slug: str, s: str) -> str:
    try:
        t = ints(s)
    except ValueError:
        t = []
    if slug == "arrays-1":
        return f"{max(t[1:])}\n"
    if slug == "arrays-2":
        a = t[1:]; u = []
        for x in a:
            if not u or u[-1] != x: u.append(x)
        return f"{len(u)}\n{' '.join(map(str,u))}\n"
    if slug == "backtracking-1":
        n = t[0]; a = sorted(t[1:]); subsets = set()
        for mask in range(1 << n):
            subsets.add(tuple(a[i] for i in range(n) if mask & (1 << i)))
        ordered = sorted(subsets)
        return "".join(("-" if not x else " ".join(map(str, x))) + "\n" for x in ordered)
    if slug == "backtracking-2":
        n = t[0]; count = 0
        def place(r, cols, d1, d2):
            nonlocal count
            if r == n: count += 1; return
            for c in range(n):
                if c not in cols and r-c not in d1 and r+c not in d2:
                    place(r+1, cols|{c}, d1|{r-c}, d2|{r+c})
        place(0, set(), set(), set())
        return f"{count}\n"
    if slug == "binary-search-1":
        n, target = t[:2]; a=t[2:2+n]
        return f"{next((i for i,x in enumerate(a) if x == target), -1)}\n"
    if slug == "binary-search-2":
        n, target=t[:2]; a=t[2:2+n]
        return f"{a.index(target) if target in a else -1}\n"
    if slug == "binary-search-trees-1":
        tokens=tree_tokens_after_n(s); nodes=parse_tree(tokens)
        valid=True
        def visit(i, lo, hi):
            nonlocal valid
            if i is None or not valid: return
            v=nodes[i]["v"]
            if not (lo < v < hi): valid=False; return
            visit(nodes[i]["l"], lo, v); visit(nodes[i]["r"], v, hi)
        if nodes: visit(0, float("-inf"), float("inf"))
        return ("VALID" if valid else "INVALID")+"\n"
    if slug == "binary-search-trees-2":
        n,k=t[:2]; vals=t[2:2+n]
        if not 1 <= k <= n: return "INVALID\n"
        return f"{sorted(vals)[k-1]}\n"
    if slug in {"binary-trees-1", "binary-trees-2", "tree-traversals-1", "tree-traversals-2"}:
        nodes=parse_tree(tree_tokens_after_n(s))
        if slug == "binary-trees-1":
            def depth(i): return 0 if i is None else 1+max(depth(nodes[i]["l"]),depth(nodes[i]["r"]))
            return f"{depth(0) if nodes else 0}\n"
        if slug == "binary-trees-2":
            def height(i):
                if i is None: return 0
                a=height(nodes[i]["l"]); b=height(nodes[i]["r"])
                if a < 0 or b < 0 or abs(a-b)>1: return -1
                return 1+max(a,b)
            return ("BALANCED" if not nodes or height(0)>=0 else "UNBALANCED")+"\n"
        if slug == "tree-traversals-1":
            q=deque([0] if nodes else []); out=[]
            while q:
                i=q.popleft(); out.append(str(nodes[i]["v"]))
                for child in (nodes[i]["l"],nodes[i]["r"]):
                    if child is not None:q.append(child)
            return " ".join(out)+"\n"
        levels=[]; q=deque([0] if nodes else [])
        while q:
            row=[]
            for _ in range(len(q)):
                i=q.popleft(); row.append(str(nodes[i]["v"]))
                for child in (nodes[i]["l"],nodes[i]["r"]):
                    if child is not None:q.append(child)
            if len(levels)%2: row.reverse()
            levels.append(" ".join(row))
        return "\n".join(levels)+("\n" if levels else "")
    if slug == "bit-manipulation-1":
        n=t[0]; return "".join(f"{x.bit_count()}\n" for x in t[1:1+n])
    if slug == "bit-manipulation-2":
        n=t[0]; x=0
        for v in t[1:1+n]: x ^= v
        return f"{x}\n"
    if slug == "breadth-first-search-1":
        n,edges,tail=graph_tokens(s); src=tail[0]
        g=[[] for _ in range(n)]
        for u,v in edges:g[u].append(v);g[v].append(u)
        d=[-1]*n;d[src]=0;q=deque([src])
        while q:
            u=q.popleft()
            for v in g[u]:
                if d[v]<0:d[v]=d[u]+1;q.append(v)
        return " ".join(map(str,d))+"\n"
    if slug == "breadth-first-search-2":
        n,sr,sc,tr,tc=t
        q=deque([(sr,sc,0)]); seen={(sr,sc)}
        moves=[(1,2),(1,-2),(-1,2),(-1,-2),(2,1),(2,-1),(-2,1),(-2,-1)]
        while q:
            r,c,d=q.popleft()
            if (r,c)==(tr,tc):return f"{d}\n"
            for dr,dc in moves:
                nr,nc=r+dr,c+dc
                if 0<=nr<n and 0<=nc<n and (nr,nc) not in seen:seen.add((nr,nc));q.append((nr,nc,d+1))
        return "-1\n"
    if slug == "counting-radix-sort-1":
        n,k=t[:2];a=t[2:2+n];return " ".join(map(str,sorted(a)))+"\n"
    if slug == "counting-radix-sort-2":
        n=t[0];a=t[1:1+n];return " ".join(map(str,sorted(a)))+"\n"
    if slug == "depth-first-search-1":
        n,edges,_=graph_tokens(s);g=[[] for _ in range(n)]
        for u,v in edges:g[u].append(v);g[v].append(u)
        seen=set();cc=0
        for i in range(n):
            if i not in seen:
                cc+=1;st=[i];seen.add(i)
                while st:
                    u=st.pop()
                    for v in g[u]:
                        if v not in seen:seen.add(v);st.append(v)
        return f"{cc}\n"
    if slug == "depth-first-search-2":
        n,edges,_=graph_tokens(s);g=[[] for _ in range(n)]
        for u,v in edges:g[u].append(v)
        color=[0]*n
        def dfs(u):
            color[u]=1
            for v in g[u]:
                if color[v]==1:return True
                if color[v]==0 and dfs(v):return True
            color[u]=2;return False
        cyc=any(color[i]==0 and dfs(i) for i in range(n))
        return ("CYCLE" if cyc else "ACYCLIC")+"\n"
    if slug == "dynamic-programming-1":
        n,amount=t[:2];coins=t[2:2+n];dp=[0]+[10**9]*amount
        for x in coins:
            for a in range(x,amount+1):dp[a]=min(dp[a],dp[a-x]+1)
        return f"{dp[amount] if dp[amount]<10**9 else -1}\n"
    if slug == "dynamic-programming-2":
        a,b=s.splitlines()[:2];dp=[0]*(len(b)+1)
        for x in a:
            prev=0
            for j,y in enumerate(b,1):
                old=dp[j]
                dp[j]=prev+1 if x==y else max(dp[j],dp[j-1])
                prev=old
        return f"{dp[-1]}\n"
    if slug == "frequency-counting-1":
        a=s.rstrip("\r\n");c=Counter(a)
        return f"{next((i for i,x in enumerate(a) if c[x]==1),-1)}\n"
    if slug == "frequency-counting-2":
        n,k=t[:2];a=t[2:2+n];c=Counter(a)
        return " ".join(map(str,sorted(c,key=lambda x:(-c[x],x))[:k]))+"\n"
    if slug == "graph-representations-1":
        n,edges,_=graph_tokens(s);g=[[] for _ in range(n)]
        for u,v in edges:g[u].append(v)
        return "".join(f"{u}: {' '.join(map(str,sorted(g[u]))) if g[u] else '-'}\n" for u in range(n))
    if slug == "graph-representations-2":
        n,m=t[:2];return f"{2*m}\n{n*n}\n"
    if slug == "greedy-1":
        lines=s.splitlines();n=int(lines[0]);iv=[tuple(map(int,x.split())) for x in lines[1:1+n]]
        iv.sort(key=lambda z:(z[1],z[0]));count=0;end=None
        for a,b in iv:
            if end is None or a>=end:count+=1;end=b
        return f"{count}\n"
    if slug == "greedy-2":
        lines=s.splitlines();n=int(lines[0]);arr=list(map(int,lines[1].split()));dep=list(map(int,lines[2].split()))
        events=sorted([(x,1) for x in arr]+[(x,-1) for x in dep],key=lambda x:(x[0],x[1]))
        cur=best=0
        for _,d in events:cur+=d;best=max(best,cur)
        return f"{best}\n"
    if slug == "hash-tables-1":
        n,target=t[:2];a=t[2:2+n];seen={}
        for i,x in enumerate(a):
            if target-x in seen:return f"{seen[target-x]} {i}\n"
            seen[x]=i
        raise ValueError("two-sum contract promised one solution")
    if slug == "hash-tables-2":
        lines=s.splitlines();n=int(lines[0]);groups={}
        for word in lines[1:1+n]:groups.setdefault("".join(sorted(word)),[]).append(word)
        return "".join(" ".join(g)+"\n" for g in groups.values())
    if slug == "heaps-and-priority-queues-1":
        n,k=t[:2];a=t[2:2+n];return " ".join(map(str,sorted(a,reverse=True)[:k]))+"\n"
    if slug == "heaps-and-priority-queues-2":
        lines=s.splitlines();k=int(lines[0]);vals=[]
        for line in lines[1:1+k]:
            row=list(map(int,line.split()));n=row[0];vals.extend(row[1:1+n])
        return " ".join(map(str,sorted(vals)))+"\n"
    if slug == "linear-search-1":
        n,target=t[:2];a=t[2:2+n];ix=[i for i,x in enumerate(a) if x==target]
        return (f"{ix[0]} {ix[-1]}" if ix else "-1 -1")+"\n"
    if slug == "linear-search-2":
        n=t[0];a=t[1:1+n]
        return (f"{min(a)} {max(a)}" if a else "EMPTY")+"\n"
    if slug == "linked-lists-1":
        n=t[0];return " ".join(map(str,reversed(t[1:1+n])))+"\n"
    if slug == "linked-lists-2":
        n,idx=t[:2];return ("YES" if idx!=-1 else "NO")+"\n"
    if slug == "merge-sort-1":
        n=t[0];a=t[1:1+n];return f"{sum(a[i]>a[j] for i in range(n) for j in range(i+1,n))}\n"
    if slug == "merge-sort-2":
        n,m=t[:2];a=t[2:2+n];b=t[2+n:2+n+m];return " ".join(map(str,sorted(a+b)))+"\n"
    if slug in {"minimum-spanning-trees-1","minimum-spanning-trees-2"}:
        n,edges,_=graph_tokens(s,True)
        parent=list(range(n));rank=[0]*n
        def find(x):
            while parent[x]!=x:parent[x]=parent[parent[x]];x=parent[x]
            return x
        def union(a,b):
            a=find(a);b=find(b)
            if a==b:return False
            if rank[a]<rank[b]:a,b=b,a
            parent[b]=a
            if rank[a]==rank[b]:rank[a]+=1
            return True
        if slug.endswith("-1"):
            total=used=0
            for u,v,w in sorted(edges,key=lambda x:x[2]):
                if union(u,v):total+=w;used+=1
            if used != n-1: return "DISCONNECTED\n"
            return f"{total}\n"
        weights=[w for _,_,w in edges]
        return ("DISTINCT_WEIGHTS" if len(set(weights))==len(weights) else "REPEATED_WEIGHTS")+"\n"
    if slug == "monotonic-stack-1":
        n=t[0];a=t[1:1+n]
        # O(n^2) reference implementation intentionally differs from the
        # expected monotonic-stack submission approach.
        out=[next((j-i for j in range(i+1,n) if a[j]>a[i]),0) for i in range(n)]
        return " ".join(map(str,out))+"\n"
    if slug == "monotonic-stack-2":
        n,k=t[:2];a=t[2:2+n]
        return " ".join(str(max(a[i:i+k])) for i in range(n-k+1))+"\n"
    if slug == "prefix-sums-1":
        lines=s.splitlines();n,q=map(int,lines[0].split());a=list(map(int,lines[1].split()));out=[]
        for line in lines[2:2+q]:l,r=map(int,line.split());out.append(str(sum(a[l:r+1])))
        return "\n".join(out)+"\n"
    if slug == "prefix-sums-2":
        n,k=t[:2];a=t[2:2+n];seen={0:1};total=ans=0
        for x in a:total+=x;ans+=seen.get(total-k,0);seen[total]=seen.get(total,0)+1
        return f"{ans}\n"
    if slug in {"problem-solving-patterns-1","sliding-window-2"}:
        a=s.rstrip("\r\n");last={};left=best=0
        for i,ch in enumerate(a):
            if ch in last and last[ch]>=left:left=last[ch]+1
            last[ch]=i;best=max(best,i-left+1)
        return f"{best}\n"
    if slug == "problem-solving-patterns-2" or slug == "two-pointers-1":
        n,target=t[:2];a=t[2:2+n];i=0;j=n-1;found=False
        while i<j:
            z=a[i]+a[j]
            if z==target:found=True;break
            if z<target:i+=1
            else:j-=1
        return ("YES" if found else "NO")+"\n"
    if slug == "queues-and-deques-1":
        lines=s.splitlines();cap,q=map(int,lines[0].split());items=deque();out=[]
        for line in lines[1:1+q]:
            z=line.split();op=z[0]
            if op=="ENQ":
                if len(items)>=cap:out.append("FULL")
                else:items.append(int(z[1]));out.append("OK")
            elif op=="DEQ":out.append(str(items.popleft()) if items else "EMPTY")
            elif op=="FRONT":out.append(str(items[0]) if items else "EMPTY")
            else:out.append("TRUE" if not items else "FALSE")
        return "\n".join(out)+"\n"
    if slug == "queues-and-deques-2":
        a=s.rstrip("\r\n");q=deque();c=Counter();out=[]
        for ch in a:
            q.append(ch);c[ch]+=1
            while q and c[q[0]]>1:q.popleft()
            out.append(q[0] if q else "#")
        return " ".join(out)+"\n"
    if slug == "quicksort-1":
        n=t[0];a=t[1:1+n];pivot=a[-1] if a else None;i=-1
        if a:
            for j in range(n-1):
                if a[j]<=pivot:i+=1;a[i],a[j]=a[j],a[i]
            pi=i+1;a[pi],a[-1]=a[-1],a[pi]
            return " ".join(map(str,a))+f"\n{pi}\n"
        return "\n-1\n"
    if slug == "quicksort-2":
        n=t[0];return " ".join(map(str,sorted(t[1:1+n])))+"\n"
    if slug == "recursion-1":
        n=t[0];return f"{sum(t[1:1+n])}\n"
    if slug == "recursion-2":
        n=t[0];a=t[1:1+n]
        return "".join(("-" if mask==0 else " ".join(str(a[i]) for i in range(n) if mask&(1<<i)))+"\n" for mask in range(1<<n))
    if slug == "shortest-paths-1":
        n,edges,tail=graph_tokens(s,True);src=tail[0];g=[[] for _ in range(n)]
        for u,v,w in edges:g[u].append((v,w))
        inf=10**30;d=[inf]*n;d[src]=0;h=[(0,src)]
        while h:
            du,u=heapq.heappop(h)
            if du!=d[u]:continue
            for v,w in g[u]:
                if du+w<d[v]:d[v]=du+w;heapq.heappush(h,(d[v],v))
        return " ".join("INF" if x==inf else str(x) for x in d)+"\n"
    if slug == "shortest-paths-2":
        n,edges,tail=graph_tokens(s,True);src=tail[0];inf=10**30;d=[inf]*n;d[src]=0
        for _ in range(n-1):
            changed=False
            for u,v,w in edges:
                if d[u]<inf and d[u]+w<d[v]:d[v]=d[u]+w;changed=True
            if not changed:break
        neg=any(d[u]<inf and d[u]+w<d[v] for u,v,w in edges)
        return ("NEGATIVE CYCLE" if neg else "NO REACHABLE NEGATIVE CYCLE")+"\n"
    if slug == "sliding-window-1":
        n,k=t[:2];a=t[2:2+n];return f"{max(sum(a[i:i+k]) for i in range(n-k+1))}\n"
    if slug == "sorting-fundamentals-1" or slug == "counting-radix-sort-2" or slug == "quicksort-2":
        n=t[0];return " ".join(map(str,sorted(t[1:1+n])))+"\n"
    if slug == "sorting-fundamentals-2":
        lines=s.splitlines();n=int(lines[0]);rows=[line.split() for line in lines[1:1+n]]
        rows=[(int(score),i,label) for i,(score,label) in enumerate(rows)]
        return " ".join(label for _,_,label in sorted(rows))+"\n"
    if slug == "stacks-1":
        line=s.rstrip("\r\n");st=[];pairs={')':'(',']':'[','}':'{'};ok=True
        for ch in line:
            if ch in "([{":st.append(ch)
            elif ch in pairs:
                if not st or st.pop()!=pairs[ch]:ok=False;break
        return ("YES" if ok and not st else "NO")+"\n"
    if slug == "stacks-2":
        n=t[0];a=t[1:1+n];out=[]
        for i,x in enumerate(a):out.append(str(next((v for v in a[i+1:] if v>x),-1)))
        return " ".join(out)+"\n"
    if slug == "strings-1":
        line=s.rstrip("\r\n");v="".join(ch.lower() for ch in line if ch.isascii() and ch.isalnum())
        return ("YES" if v==v[::-1] else "NO")+"\n"
    if slug == "strings-2":
        a=s.rstrip("\r\n");c=Counter(a);return f"{next((i for i,ch in enumerate(a) if c[ch]==1),-1)}\n"
    if slug == "topological-sort-1" or slug == "topological-sort-2":
        n,edges,_=graph_tokens(s);g=[[] for _ in range(n)];ind=[0]*n
        for u,v in edges:g[u].append(v);ind[v]+=1
        h=[i for i,x in enumerate(ind) if x==0];heapq.heapify(h);order=[]
        while h:
            u=heapq.heappop(h);order.append(u)
            for v in g[u]:
                ind[v]-=1
                if ind[v]==0:heapq.heappush(h,v)
        if slug.endswith("-1"):return ("POSSIBLE" if len(order)==n else "IMPOSSIBLE")+"\n"
        return (" ".join(map(str,order)) if len(order)==n else "CYCLE")+"\n"
    if slug == "tries-1":
        lines=s.splitlines();n,q=map(int,lines[0].split());words=lines[1:1+n];queries=lines[1+n:1+n+q]
        return "".join(("YES" if any(w.startswith(p) for w in words) else "NO")+"\n" for p in queries)
    if slug == "tries-2":
        lines=s.splitlines();q=int(lines[0]);words=set();out=[]
        for line in lines[1:1+q]:
            op,w=line.split()
            if op=="INSERT":words.add(w)
            elif op=="SEARCH":out.append("YES" if w in words else "NO")
            elif op=="PREFIX":out.append("YES" if any(x.startswith(w) for x in words) else "NO")
        return "\n".join(out)+("\n" if out else "")
    if slug == "two-pointers-2":
        n,target=t[:2];a=[x for x in t[2:2+n] if x!=target]
        return f"{len(a)}\n{' '.join(map(str,a))}\n"
    if slug == "union-find-1":
        lines=s.splitlines();n,q=map(int,lines[0].split());p=list(range(n));sz=[1]*n;out=[]
        def find(x):
            while p[x]!=x:p[x]=p[p[x]];x=p[x]
            return x
        for line in lines[1:1+q]:
            op,a,b=line.split();a=int(a);b=int(b);ra=find(a);rb=find(b)
            if op=="UNION":
                if ra!=rb:
                    if sz[ra]<sz[rb]:ra,rb=rb,ra
                    p[rb]=ra;sz[ra]+=sz[rb]
            else:out.append("YES" if ra==rb else "NO")
        return "\n".join(out)+"\n"
    if slug == "union-find-2":
        n,edges,_=graph_tokens(s);p=list(range(n))
        def find(x):
            while p[x]!=x:p[x]=p[p[x]];x=p[x]
            return x
        for u,v in edges:
            a=find(u);b=find(v)
            if a==b:return f"{u} {v}\n"
            p[a]=b
        return "NONE\n"
    raise KeyError(f"No reference oracle registered for {slug}")


def main() -> None:
    payload=json.loads(MANIFEST.read_text(encoding="utf-8"))
    candidates=payload["candidates"]
    failures=[]
    for item in candidates:
        slug=item["slug"]
        try:
            actual=run(slug,item["sample"]["stdin"])
            expected=item["sample"]["expectedStdout"]
            if norm(actual)!=norm(expected):
                failures.append((slug,expected,actual))
        except Exception as exc:
            failures.append((slug,"oracle execution",f"{type(exc).__name__}: {exc}"))
    if failures:
        print(f"DSA candidate sample verification: {len(candidates)-len(failures)}/{len(candidates)} passed; {len(failures)} discrepancies")
        for slug,expected,actual in failures:
            print(f"\nFAIL {slug}\n expected: {expected!r}\n actual:   {actual!r}")
        raise SystemExit(1)
    print(f"DSA candidate sample verification: {len(candidates)}/{len(candidates)} passed against independent Python reference oracles")
    print("This verifies the draft sample I/O contracts only; no testcase or judge configuration is approved.")

if __name__ == "__main__":
    main()
