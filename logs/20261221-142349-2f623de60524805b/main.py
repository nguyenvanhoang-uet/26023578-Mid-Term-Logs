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
  
a=list(map(int,input().split()))
n=len(a)
for i in range(n):
  for j in range(0,n-i-1):
    if check(a[j],a[j+1]):
      a[j],a[j+1]=a[j+1],a[j]
print(*a)