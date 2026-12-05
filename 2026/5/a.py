with open(input(),'r') as f:
  line=f.readline()

buttons=line.split()
print(buttons)

from collections import deque

def mult(a,x):
  return 

q=deque([("0",0)]) #curr,distance
r = set()
while q:
  print(q)
  c,d=q.popleft()
  if d == 3:
    r.add(int(c))
    continue
  for b in buttons:
    if len(b) == 3:
      q.append((c+b[1],d+1))
    if '*' in b:
      q.append((str(int(c)*int(b[2])),d+1))
    if '/' in b:
      q.append((str(int(int(c)/int(b[2]))),d+1))
    if '->' in b:
      q.append(("".join(map(lambda x: x if x!=b[1] else b[4],c)),d+1))
    if 'oct' in b:
      q.append((str(oct(int(c))[2:]),d+1))
    if 'bksp' in b:
      q.append(('0' if len(c)==1 else c[:-1],d+1))
print(sum(r))