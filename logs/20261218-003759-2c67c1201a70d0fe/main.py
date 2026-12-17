a=list(map(int,input().split()))
for i in range(len(a)-1):
  minval=i
  for j in range(0,len(a)):
    if minval%2==0 and j%2==0 and a[j]<a[i]:
      minval=j
  a[i],a[minval]=a[minval],a[i]
print(a)