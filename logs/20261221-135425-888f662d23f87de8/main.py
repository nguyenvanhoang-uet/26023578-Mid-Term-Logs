def fibo(x):
  f1=1
  f2=1
  while f1<=x:
    f3=f1+f2
    f1=f2
    f2=f3
  return f1
a=int(input())
while a<=0:
  a=int(input())
print(fibo(a))