s=list(map(int,input()).split())
d={}
for i in range(len(s)):
  if s[i] not in d:
    d[s[i]]=1
  else:
    d[s[i]]+=1
maxl=0
for i in d:
  if i+1 in d:
    maxl=max(maxl,d[i]+d[i+1])
print(maxl)