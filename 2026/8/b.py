with open(input(),'r') as f:
  seedline,startline,lengthline=map(lambda x: x.strip(), f.readlines())

seed=seedline.split()[1]
start=int(startline.split()[2])+100_000_000_000_000
length=int(lengthline.split()[2])

def minn(x):
  n=1
  while n*(n+1)//2 <= x:
    n+=1
  return n-1

s=len(seed)
def src(x):
  while x>=s:
    d=x-s
    n=minn(d)
    off=d-n*(n+1)//2
    x=2*n-off
  return seed[x]

print(''.join(src(start-1+i) for i in range(length)))