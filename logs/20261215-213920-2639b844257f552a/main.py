s=input().strip()
key=input().strip()
left=0
right=0
sc=""
cnt=0
while right<s.len():
  while right-left+1==len(key):
    if sc==key:
      cnt+=1
    else:
      right+=1
      sc+=s[right]
      left+=1
      sc=sc[0:1]
print(cnt)
      