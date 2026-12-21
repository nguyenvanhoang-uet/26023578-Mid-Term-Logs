def classifyNumber(n):
  tong =0
  for i in range(1,n):
    if n%i==0:
      tong+=i
  if tong == n:
    return 0
  elif tong <n:
    return -1
  else:
    return 1
n = int(input())
if n<=0:
  print(-1)
else:
  print(classifyNumber(n))