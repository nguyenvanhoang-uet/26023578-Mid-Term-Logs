a=list(map(int,input().split()))
d={}
for i in range(len(a)):
  if a[i] not in d:
    d[a[i]]=1
  else:
    d[a[i]]+=1
r=0
for k,v in d.items():
  if k==0:
    r+=1
  if v>k:
    r+=v-k
  elif k<v:
    r+=v
print(r)
  