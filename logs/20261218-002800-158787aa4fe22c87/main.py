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
for i in range(len(a)-1):
  minval=i
  for j in range(i,len(a)):
    if check(a[j])==k and check(a[i])==k and a[j]<a[minval]:
      minval=j
  a[i],a[minval]=a[minval],a[i]
print(*a)
