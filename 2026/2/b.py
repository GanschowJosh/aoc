from collections import Counter
with open(input(),'r') as f:
  prog=f.readlines()[0]

patt='roygbv'
pos={x:i for i,x in enumerate(patt)}

def dist(a,b):
  if pos[b]>pos[a]: return pos[b]-pos[a]
  else: return 6-pos[a]+pos[b]

avail=Counter(prog)
tot=0
order='rvbgyo'
last='r'
for i,n in enumerate(order):
  print(avail)
  tot+=6*avail[n]
  if i+1 < 6 and order[i+1] in avail:
    tot+=dist(last,order[i+1])
    last=order[i+1]
    avail[order[i+1]]-=1
print(tot)