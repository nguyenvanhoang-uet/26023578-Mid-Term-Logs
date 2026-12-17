def check(x):
  cnt=0
  if x<0:
    x*=-1
  while x>0:
    x//=10
    cnt+=1
  return cnt
a=list(map(int,input().split()))
k=int(input())
tong=0
for i in a:
  if check(i)==k:
    tong+=i
print(tong)
