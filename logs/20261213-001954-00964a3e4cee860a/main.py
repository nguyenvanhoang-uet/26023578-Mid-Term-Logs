n,m=map(int,input().split())
a=list(map(int,input().split()))
b=[]
minval=a[0]
left=0
right=0
while right<n:
  if a[right]<minval:
    minval=a[right]
  if right-left+1==m:
    b.append(minval)
    if a[left]==minval:
      minval=a[left+1]
    left+=1
    right=left+1
  right+=1
print(*b)