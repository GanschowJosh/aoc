with open(input(),'r') as f:
  prog=f.readlines()[0]

patt='roygbv'
pos={x:i for i,x in enumerate(patt)}

def dist(a,b):
  if pos[b]>pos[a]: return pos[b]-pos[a]
  else: return 6-pos[a]+pos[b]

tot=0
curr='r'
for p in prog:
  tot+=dist(curr,p)
  curr=p
print(tot)