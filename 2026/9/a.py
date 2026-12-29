with open(input(),'r') as f:
  lines=f.readlines()

gr=[]
for line in lines:
  gr.append(bytearray(line.strip(), 'ascii'))

rows,cols=len(gr),len(gr[0])
done=[[False for _ in range(cols)] for _ in range(rows)]

OBSTRUCTION = ord('#')
DAMAGED = ord('.')
VERT = ord('|')
HOR = ord('-')
F=ord('F')
SEVEN=ord('7')
L=ord('L')
J=ord('J')

neighbors=[[-1,0],[0,-1],[0,1],[1,0]]

imply_map = {
  int('0b0011',2): J,
  int('0b0110',2): HOR,
  int('0b1100',2): F,
  int('0b0101',2): L,
  int('0b1001',2): VERT,
  int('0b1010',2): SEVEN
}

points_at = {tile: mask for mask, tile in imply_map.items()}

block_map = {mask ^ 0b1111: tile for mask, tile in imply_map.items()}

def print_gr():
  for row in gr:
    print(row.decode('ascii'))
  print('\n\n')


found = True
while found:
  found=False
  for i in range(rows):
    for j in range(cols):
      if gr[i][j] != DAMAGED:
        continue
      bmask=0
      kmask=0
      for nidx,(di,dj) in enumerate(neighbors):
        ni,nj=di+i,dj+j
        if not (0 <= ni < rows and 0 <= nj < cols) or gr[ni][nj] == OBSTRUCTION:
          bmask |= 1 << nidx
        elif points_at.get(gr[ni][nj], 0) & (1 << (3-nidx)):
          kmask |= 1 << nidx
        elif gr[ni][nj] != DAMAGED:
          bmask |= 1 << nidx
      if kmask.bit_count() == 2:
        gr[i][j]=imply_map[kmask]
      elif bmask.bit_count() == 2:
        gr[i][j]=block_map[bmask]
      else:
        continue
      found=True
      done[i][j]=True
    # print_gr()

cost={
  VERT: 2,
  HOR: 3,
  F: 5,
  SEVEN: 7,
  L: 11,
  J: 13
}
tot=0
for i in range(rows):
  for j in range(cols):
    if gr[i][j] in cost:
      tot+=(cost[gr[i][j]]*(i+1+j*1000))
print(tot)