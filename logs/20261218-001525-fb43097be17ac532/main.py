a=list(map(int,input().split()))
for i in range(len(s)-1):
  minval=i
  for j in range(i,len(s)):
    if a[j] %2==1 and a[j]>a[i]:
      minval=j
  a[i]=a[minval]
print(a)