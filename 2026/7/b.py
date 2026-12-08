with open(input(),'r') as f:
  lines=f.readlines()

from collections import defaultdict
loc={'':('',0,0)}
offs=[]
mids=[]
for line in lines:
  wrd=line.split()
  a=wrd[0]
  loc[a]=(a,0,0)
  if 'between' in wrd:
    b,c=wrd[3],wrd[5]
    mids.append((a,b,c))
    loc[b]=(b,0,0)
    loc[c]=(c,0,0)
  else:
    if 'from' in wrd:
      b=wrd[4]
      x,y=map(int, wrd[2].split(','))
    else:
      b=''
      x,y=map(int,wrd[3].split(','))
    loc[b]=(b,0,0)
    offs.append((a,b,x,y))

def join(a,b,dx,dy):
  a,ax,ay=loc[a]
  b,bx,by=loc[b]
  if a==b: return
  dx,dy=dx+bx-ax,dy+by-ay
  if a=='':
    a,b=b,a
    dx,dy=-dx,-dy
  for n,(g,x,y) in loc.items():
    if g==a:
      loc[n]=(b,x+dx,y+dy)

for o in offs:
  join(*o)

def guess():
  seen={}
  for a,b,c in mids:
    cnt=defaultdict(int)
    dx=dy=0
    for n,k in ((a,2),(b,-1),(c,-1)):
      g,x,y=loc[n]
      cnt[g]+=k
      dx-=x*k
      dy-=y*k
    ts=sorted((g,k) for g,k in cnt.items() if k)
    if len(ts) == 2:
      (a,k),(b,_)=ts
      return a,b,dx//k,dy//k
    if len(ts)==3:
      for i,(a,k) in enumerate(ts):
        p=tuple(ts[:i]+ts[i+1:])
        if p in seen:
          b,x,y=seen[p]
          if a!=b: return a,b,(dx-x)//k,(dy-y)//k
        seen[p]=a,dx,dy

while g:=guess():
  join(*g)
print(f"{loc['X'][1]},{loc['X'][2]}")
