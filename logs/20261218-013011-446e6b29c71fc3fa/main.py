a=list(map(int,input().split()))
b=[]
c=[]
for i in range (0,len(a)):
  if a[i]<a[i+1]:
    b.append(a[i])
  else:
    c.append(b)
    b=[]
f=[]
maxl=0
for i in range(len(c)):
  e=c[i]
  if len(e)>maxl:
    maxl=len(e)
    f=e
print(*f)