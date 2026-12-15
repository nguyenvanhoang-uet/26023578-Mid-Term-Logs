def fib(n: int) -> int:
    f0=0
    f1=1
    for i in range(2,n+1):
      f2=f0+f1
      f0=f1
      f1=f2
    return f1
n = int(input())
if n==0:
  print(0)
elif n==1:
  print(1)
else:
  print(fib(n))