s=input().strip()
key=input().strip()
cs=""
cnt=0
for i in range (len(s)):
  for j in range(i,len(key)):
    cs+=s[j]
    if cs==key:
      cnt+=1
print(cnt)

      