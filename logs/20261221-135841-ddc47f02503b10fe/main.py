def fibo(x):
  f1=1
  f2=1
  idx=2
  while True:
    f3=f1+f2
    if f3<=x:
      idx+=1
      f1=f2
      f2=f3
    else:
      return f2,idx
a=int(input())
if a<=0:
  print("Nhap so nguyen duong")
else:
  so,vt=fibo(a)
  print(so,vt)