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
  # print(q)
  c,d=q.popleft()
  for b in buttons:
    if len(b) == 3:
      n=c+b[1]
      if len(n) > 4:
        n=c
    if '*' in b:
      n=str(int(c)*int(b[2]))
      if len(n)>4:
        n=int(c)
    if '/' in b:
      n=str(int(int(c)/int(b[2])))
    if '->' in b:
      n="".join(map(lambda x: x if x!=b[1] else b[4],c))
    if 'oct' in b:
      n=str(oct(int(c))[2:])
      if len(n) > 4:
        n=c
    if 'bksp' in b:
      n='0' if len(c)==1 else c[:-1]
    if int(n) in r: continue
    r.add(int(n))
    q.append((n,d+1))
print(sum(r))