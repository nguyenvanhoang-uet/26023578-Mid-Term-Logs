def check(x,y):
  d1=x%10
  d2=y%10
  if d1<d2:
    return True
  else:
    if d2==d1:
      if x<y:
        return True
    else:
      return False
    return False
  
a=list(map(int,input().split()))
n=len(a)
for i in range(n-1):
  minv=i
  for j in range(i+1,n):
    if check(a[minv],a[j]):
      minv=j
  a[minv],a[j]=a[j],a[minv]
print(*a)