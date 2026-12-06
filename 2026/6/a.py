with open(input(),'r') as f:
  lines=f.readlines()

from collections import defaultdict,deque
gr=defaultdict(set)
for line in lines:
  a,b=line.split('-')
  a=int(a)
  b=list(map(int, b.split(',')))
  for bb in b:
    gr[a].add(bb)
    gr[bb].add(a)

# print(gr)

edges=list(k for k,v in gr.items() if len(v) in (2,3))
dist={v:0 for v in edges}
q=deque(dist.keys())

while q:
  v=q.popleft()
  for n in gr[v]:
    if n in dist: continue
    dist[n]=dist[v]+1
    q.append(n)

# print(dist)
mx=-1
bst=None
for k,v in dist.items():
  if v > mx:
    bst=k
    mx=v
print(bst)
