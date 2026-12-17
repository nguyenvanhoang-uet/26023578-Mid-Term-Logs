a=list(map(int,input().split()))
b=[]
c=[]
for i in range (1,len(a)):
  if a[i]>a[i-1]:
    if a[i-1] not in b:
      b.append(a[i-1])
    b.append(a[i])
  else:
    c.append(b)
    b=[]
if b:
  c.append(b)
f=[]
maxl=0
for i in range(len(c)):
  e=c[i]
  if len(e)>maxl:
    maxl=len(e)
    f=e
print(*f)