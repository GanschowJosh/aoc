with open(input(),'r') as f:
  seedline,startline,lengthline=map(lambda x: x.strip(), f.readlines())

seed=seedline.split()[1]
start=int(startline.split()[2])
length=int(lengthline.split()[2])

n=0
curr=seed[:]
while len(curr) < start+length:
  a=curr[n:2*n+1][::-1]
  curr+=a
  n+=1
print(curr[start-1:start+length-1])