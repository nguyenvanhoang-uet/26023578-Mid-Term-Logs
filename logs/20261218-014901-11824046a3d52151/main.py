a=list(map(int,input().split()))
n=len(a)
if n==0:
  print()
else:
  dp=[1]*n
  trace=[-1]*n
  for i in range(n):
    for j in range(i):
      if a[i]>=a[j] and dp[j]+1>dp[i]:
        dp[i]=dp[j]+1
        trace[i]=j
maxl=max(dp)
end=dp.index(maxl)
lis=[]
curr=end
while curr !=-1:
  lis.append(a[curr])
  curr=trace[curr]
lis.reverse()
print(*lis)