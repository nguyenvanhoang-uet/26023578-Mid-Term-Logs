f=list(map(int,input().split()))
a=sorted(f)
g=list(map(int,input().split()))
b=sorted(g)
n=len(a)
m=len(b)
c=[0]*(m+n)
i=0
j=0
k=0
print(a)
while i<n and j<m:
  if a[i]<=a[j]:
    c[k]=a[i]
    i+=1
    k+=1
  else:
    c[k]=b[j]
    j+=1
    k+=1
while i<n:
  c[k]=a[i]
  i+=1
  k+=1
while j<m:
  c[k]=b[j]
  j+=1
  k+=1
print(*c)