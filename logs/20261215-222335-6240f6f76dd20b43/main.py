def check(a,x):
  d={}
  cnt=0
  for i in range(len(a)):
    b=x-a[i]
    if b in d:
      d[b]+=1
    else:
      cnt+=d[b]
      d[b]=d.get(b,0)+1
  return cnt
a=list(map(int,input().split()))
x=int(input())
print(check(a,x))