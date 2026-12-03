from itertools import combinations
with open(input(),'r') as f:
  gr=list(map(lambda x: bytearray(x.strip(),'ascii'),f.readlines()))


r,c=len(gr),len(gr[0])
HASH=ord('#')
trees=[(i,j)for i in range(r) for j in range(c) if gr[i][j]==HASH]
ct=0
for (x,y),(a,b) in combinations(trees,2):
  dx,dy=a-x,b-y
  for u,v in [(-dy,dx),(dy,-dx)]:
    if (x+u,y+v) in trees and (a+u,b+v) in trees:
      ct+=1

print(ct//4)