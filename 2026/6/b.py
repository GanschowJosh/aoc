with open(input(),'r') as f:
  lines=f.readlines()

from collections import defaultdict,deque
gr=defaultdict(set)
fellas=set()
for line in lines:
  a,b=line.split('-')
  a=int(a)
  fellas.add(a)
  b=list(map(int, b.split(',')))
  for bb in b:
    gr[a].add(bb)
    fellas.add(bb)
    gr[bb].add(a)

# print(gr)
corners=list(k for k,v in gr.items() if len(v)==2)
coords={}
A=corners[0]
coords[A]=(0,0)
adist={}
adist[A]=0

q=deque([(A,0)])
while q:
  c,d=q.popleft()
  for n in gr[c]:
    if n in adist: continue
    adist[n]=d+1
    q.append((n,d+1))

mx=0
bst=None
for i,c in enumerate(corners): #opposite corner
  if adist[c] > mx: 
    bst=c
    mx=adist[c]
for i,c in enumerate(corners): #non-opposite
  if c not in (A,bst):
    B=c

w=adist[B]
coords[B]=(w,0)

bdist={}
bdist[B]=0
q=deque([(B,0)])
while q:
  c,d=q.popleft()
  for n in gr[c]:
    if n in bdist: continue
    bdist[n]=d+1
    q.append((n,d+1))

for fella in fellas:
  y=(adist[fella]+bdist[fella]-w)//2
  x=adist[fella]-y
  coords[fella]=(x,y)

from itertools import product
def rot(pt,sw,sx,sy):
  x,y=pt
  if sw:
    x,y=y,x
  return sx*x,sy*y

test=False
if test:
  c1=11,20
  c2=10,22
  c3=12,20
  targ=7
else:
  c1=47,30
  c2=29,59
  c3=56,35
  targ=2026


for sw,sx,sy in product((False,True),(1,-1),(1,-1)):
  x1,y1=rot(coords[1],sw,sx,sy)
  dx,dy=c1[0]-x1,c1[1]-y1

  x2,y2=rot(coords[2],sw,sx,sy)
  if(x2+dx,y2+dy)!=c2: continue

  x3,y3=rot(coords[3],sw,sx,sy)
  if (x3+dx,y3+dy)!=c3: continue

  x,y=rot(coords[targ],sw,sx,sy)
  print(f"{x+dx},{y+dy}")
  break