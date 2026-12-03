with open(input(),'r') as f:
  gr=list(map(lambda x: bytearray(x.strip(),'ascii'),f.readlines()))

r,c=len(gr),len(gr[0])
HASH=ord('#')
ct=0
for i in range(r):
  for j in range(c):
    for k in range(1,r-i):
      if gr[i][j]==HASH and i+k < r and gr[i+k][j]==HASH and j+k < c and gr[i+k][j+k]==HASH and gr[i][j+k]==HASH:
        print(i,j)
        ct+=1
print(ct)