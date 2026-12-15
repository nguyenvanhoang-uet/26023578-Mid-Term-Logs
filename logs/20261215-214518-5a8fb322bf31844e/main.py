s=input().strip()
key=input().strip()
right=0
sc=""
cnt=0
while right<len(s):
  while (right-left+1==len(key)) and (sc==key):
      cnt+=1
      right+=1
      sc+=s[right]
      sc=sc[0:1]
  right+=1
print(cnt)
      