def fibo(x):
  f1=1
  f2=1
  idx=2
  while f1<=x:
    f3=f1+f2
    idx+=1
    f1=f2
    f2=f3
  return f1,idx
a=int(input())
if a<=0:
  print("Nhap so nguyen duong")
else:
  so,vt=fibo(a)
  print(so,vt)