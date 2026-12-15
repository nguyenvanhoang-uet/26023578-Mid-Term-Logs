def check(a,x):
  d={}
  cnt=0
  for i in range(len(arr)):
    b=x-a[i]
    if b in d:
      d[b]+=1
      cnt+=d[b]
    else:
      d[b]=d.get(b,0)+1
  return cnt
a=list(map(int,input().split()))
x=int(input())
print(check(a,x))