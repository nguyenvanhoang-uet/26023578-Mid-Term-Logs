def sang(n):
  f=[True]*(n)
  f[0]=f[1]=False
  for i in range(2,int(n*0.5)+1):
    if f[i]:
      for j in range(i*i,n,i):
        f[j]=False
  return f
n=int(input())
ngto=sang(n)
a=[]
b=[]
for i in range(2,len(ngto)):
  if not ngto[i]:
    b.append(i)
  else:
    a.append(b)
    b=[]
if b:
  a.append(b)
maxl=0
d=[]
for i in range(len(a)):
  c=a[i]
  if len(c)>maxl:
    maxl=len(c)
    d=c
for i in d:
  print(i,end=", ")
    