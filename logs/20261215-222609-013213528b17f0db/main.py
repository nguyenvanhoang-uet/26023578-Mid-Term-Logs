def check(a,x):
  d={}
  cnt=0
  for i in range(len(a)):
    b=x-a[i]
    if b in d:
      cnt+=d[b]
    d[a[i]]=d.get(a[i],0)+1
  return cnt
a=list(map(int,input().split()))
x=int(input())
print(check(a,x))