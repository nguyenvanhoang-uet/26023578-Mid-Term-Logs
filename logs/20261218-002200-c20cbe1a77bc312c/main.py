a=list(map(int,input().split()))
for i in range(len(a)-1):
  minval=i
  for j in range(i,len(a)):
    if a[j] %2==1 and a[minval] %2==1 and a[j]<a[minval]:
      minval=j
  a[i],a[minval]=a[minval],a[i]
print(*a)