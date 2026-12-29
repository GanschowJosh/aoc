import sys
from collections import deque
sys.setrecursionlimit(1000000)
with open(input(),'r') as f:
  lines=f.readlines()

gr=[]
for line in lines:
  gr.append(bytearray(line.strip(), 'ascii'))

rows,cols=len(gr),len(gr[0])

OBSTRUCTION = ord('#')
DAMAGED = ord('.')
VERT = ord('|')
HOR = ord('-')
F=ord('F')
SEVEN=ord('7')
L=ord('L')
J=ord('J')

neighbors=[[-1,0],[0,-1],[0,1],[1,0]]

imply_map = {
  int('0b0011',2): J,
  int('0b0110',2): HOR,
  int('0b1100',2): F,
  int('0b0101',2): L,
  int('0b1001',2): VERT,
  int('0b1010',2): SEVEN
}

points_at = {tile: mask for mask, tile in imply_map.items()}

block_map = {mask ^ int('0b1111',2): tile for mask, tile in imply_map.items()}

needed=sum(c!=OBSTRUCTION for row in gr for c in row)
dec=sum(c not in (OBSTRUCTION,DAMAGED) for row in gr for c in row)


par=list(range(rows*cols))
sz=[1]*(rows*cols)
def find(a):
  while par[a]!=a: a=par[a]
  return a

for i in range(rows):
  for j in range(cols):
    s=gr[i][j]
    if s not in points_at: continue
    for nidx,(di,dj) in enumerate(neighbors):
      if not (points_at[s] & (1 << nidx)): continue
      ni,nj=i+di,j+dj
      if not (0 <= ni < rows and 0 <= nj < cols): continue
      t=gr[ni][nj]
      if t not in points_at or not (points_at[t] & (1 << (3-nidx))): continue
      if i*cols+j > ni*cols+nj: continue
      a,b=find(i*cols+j),find(ni*cols+nj)
      if a==b: continue
      if sz[a]<sz[b]: a,b=b,a
      par[b]=a
      sz[a]+=sz[b]

trail=[]
q=deque((i,j) for i in range(rows) for j in range(cols) if gr[i][j]==DAMAGED)

def decide(i,j,tile):
  global dec
  gr[i][j]=tile
  dec+=1
  trail.append((0,i,j))
  m=points_at[tile]
  for nidx,(di,dj) in enumerate(neighbors):
    if not (m & (1 << nidx)): continue
    ni,nj=i+di,j+dj
    if not (0 <= ni < rows and 0 <= nj < cols) or gr[ni][nj]==OBSTRUCTION:
      return False
    t=gr[ni][nj]
    if t==DAMAGED: continue
    if not (points_at[t] & (1 << (3-nidx))): return False
    a,b=find(i*cols+j),find(ni*cols+nj)
    if a==b:
      if sz[a]!=needed: return False
    else:
      if sz[a]<sz[b]: a,b=b,a
      par[b]=a
      sz[a]+=sz[b]
      trail.append((1,b,a))
  for nidx,(di,dj) in enumerate(neighbors):
    ni,nj=i+di,j+dj
    if 0 <= ni < rows and 0 <= nj < cols and gr[ni][nj]==DAMAGED:
      q.append((ni,nj))
  return True

def undo(mark):
  global dec
  while len(trail)>mark:
    t=trail.pop()
    if t[0]==0:
      _,ii,jj=t
      gr[ii][jj]=DAMAGED
      dec-=1
      q.append((ii,jj))
    else:
      _,child,root=t
      par[child]=child
      sz[root]-=sz[child]

def cell_masks(i,j):
  bmask=kmask=0
  for nidx,(di,dj) in enumerate(neighbors):
    ni,nj=i+di,j+dj
    if not (0 <= ni < rows and 0 <= nj < cols) or gr[ni][nj]==OBSTRUCTION:
      bmask|=1<<nidx
    elif points_at.get(gr[ni][nj], 0) & (1 << (3-nidx)):
      kmask|=1<<nidx
    elif gr[ni][nj]!=DAMAGED:
      bmask|=1<<nidx
  return kmask,bmask

def propagate():
  while q:
    i,j=q.pop()
    if gr[i][j]!=DAMAGED: continue
    kmask,bmask=cell_masks(i,j)
    if kmask.bit_count()==2:
      if not decide(i,j,imply_map[kmask]): return False
    elif bmask.bit_count()==2:
      if not decide(i,j,block_map[bmask]): return False
  return True

FIRST=True

nodes=[0]

def search():
  global FIRST
  if FIRST:
    FIRST=False
    if not propagate(): return False
  if dec==needed: return True
  best=None
  bestn=99
  bestk=0
  for i in range(rows):
    for j in range(cols):
      if gr[i][j]!=DAMAGED: continue
      kmask,bmask=cell_masks(i,j)
      ca=(~bmask & int('0b1111',2)).bit_count()
      if kmask and not (kmask & (kmask-1)):
        nc=ca-1
      elif kmask & (kmask-1):
        nc=1
      else:
        nc=ca*(ca-1)//2
      if nc<bestn:
        bestn,best,bestk=nc,(i,j),kmask
        if bestn<=2: break
  if best is None or bestn>6: return False
  i,j=best
  allow=~cell_masks(i,j)[1] & int('0b1111',2)
  bits=[1<<d for d in range(4) if allow>>d & 1]
  cands=[imply_map[a|b] for a in bits for b in bits if a<b and (a|b) & bestk==bestk]
  for tile in cands:
    nodes[0]+=1
    mark=len(trail)
    if decide(i,j,tile) and search(): return True
    undo(mark)
  return False

search()

cost={
  VERT: 2,
  HOR: 3,
  F: 5,
  SEVEN: 7,
  L: 11,
  J: 13
}
tot=0
for i in range(rows):
  for j in range(cols):
    if gr[i][j] in cost:
      tot+=(cost[gr[i][j]]*(i+1+j*1000))
print(tot)