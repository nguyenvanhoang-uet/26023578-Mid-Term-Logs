def sang(b):
  ngto=[True]*(b+1)
  ngto[0]=ngto[1]=False
  for i in range(2,int(b**0.5)+1):
    if ngto[i]:
      for j in range (i*i,b+1,i):
        ngto[j]=False
  return ngto
a,b=map(int,input().split())
fact=sang(b)
s=0
for i in range(a,b+1):
  if (ngto[i]):
    s+=i
print(s)
  