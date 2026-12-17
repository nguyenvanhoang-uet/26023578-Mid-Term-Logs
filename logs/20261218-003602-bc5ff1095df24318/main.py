a=list(map(int,input().split()))
for i in range(len(a)):
  minval=i
  for j in range(i,len(a)):
    if i%2==0 and j%2==0 and a[j]<a[i]:
      minval=j
  a[i],a[minval]=a[minval],a[i]
print(a)