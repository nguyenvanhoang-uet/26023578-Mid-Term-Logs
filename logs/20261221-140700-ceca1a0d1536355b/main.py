def classifyNumber(n):
  tong =0
  for i in range(1,int(n**0.5)+1):
    if n%i==0:
      tong+=i
      if n//i != i:
        tong+=n//i
  tong-=n
  if tong == n:
    return 0
  elif tong <n:
    return -1
  else:
    return 1
n = int(input())
if n==1:
  print(0)
else:
  print(classifyNumber(n))