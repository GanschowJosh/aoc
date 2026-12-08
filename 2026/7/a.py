with open(input(),'r') as f:
  lines=f.readlines()

from collections import defaultdict,deque
loc=defaultdict(tuple)
req=defaultdict(list)
helps=defaultdict(list)
offset=defaultdict(list)

for line in lines:
  wrd=line.split()
  if 'between' in wrd:
    req[wrd[0]].append((wrd[3],wrd[5]))
    helps[wrd[3]].append(wrd[0])
    helps[wrd[5]].append(wrd[0])
  elif 'from' in wrd:
    req[wrd[0]].append((wrd[4],))
    helps[wrd[4]].append(wrd[0])
    x,y=map(int, wrd[2].split(","))
    offset[wrd[0]]=(x,y)
  else:
    x,y=map(int,wrd[3].split(","))
    loc[wrd[0]]=(x,y)

q=deque(loc.keys())
while q:
  c=q.popleft()
  # print(c,q,loc,helps,c in loc)
  ap=False
  if any(all(aa in loc for aa in a) for a in req[c]):
    for a in req[c]:
      if all(aa in loc for aa in a):
        r=a
    if len(r) == 1:
      loc[c]=(loc[r[0]][0]+offset[c][0],loc[r[0]][1]+offset[c][1])
    else:
      loc[c]=((loc[r[0]][0]+loc[r[1]][0])//2,(loc[r[0]][1]+loc[r[1]][1])//2)
    ap=True
  if ap or c in loc:
    # print('here')
    for n in helps[c]:
      q.append(n)

print(f"{loc['SHOVEL'][0]},{loc['SHOVEL'][1]}")