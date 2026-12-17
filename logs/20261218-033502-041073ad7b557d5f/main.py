a=eval(input())
m=int(input())
n=len(a)
maxm=0
for i in range(n):
  cs=0
  for j in range(i,n):
    cs+=a[j]
    maxm=max(maxm,cs%m)
print(maxm)