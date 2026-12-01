from collections import Counter
with open(input(),'r') as f:
  nums=list(map(int, f.readlines()))

c=Counter(nums)
m=1
for i in sorted(c.items(), key=lambda x: x[1], reverse=True)[:3]:
  print(i)
  m*=i[0]
print(m)