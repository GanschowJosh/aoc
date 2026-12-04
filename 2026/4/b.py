with open(input(),'r') as f:
  line=''.join(map(lambda x: x.strip(), f.readlines()))

def eq(iter):
  return len(set(iter)-{'?'})<=1

def chunks(l,c):
  chunk=[]
  for x in l:
    chunk.append(x)
    if len(chunk)==c:
      yield tuple(chunk)
      chunk=[]
  if chunk:
    while len(chunk) < c:
      chunk.append('?')
    yield tuple(chunk)
  
def feas(l,c):
  return all(eq(co) for co in zip(*chunks(l,c)))

b=len(line)
for c in range(1,b):
  if feas(line, c):
    b=c
    break
# print(line, b)
print(b)