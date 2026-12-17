a=list(map(int,input().split()))
d={}
for i in range(len(a)):
  if a[i] not in d:
    d[a[i]]=1
  else:
    d[a[i]]+=1
r=0
for k,v in d.items():
  if v>k:
    r+=v-k
  elif v<k:
    r+=v
print(r)
  