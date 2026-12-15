s=input().strip()
key=input().strip()
left=0
right=0
sc=""
cnt=0
while right<len(s):
  while (right-left+1==len(key)) and (sc==key):
      cnt+=1
      right+=1
      sc+=s[right]
      left+=1
      sc=sc[0:1]
  right+=1
  sc+=s[right]
print(cnt)
      