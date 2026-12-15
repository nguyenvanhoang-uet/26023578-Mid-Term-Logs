s=input().strip()
key=input().strip()
cnt=0
for i in range (len(s)):
  cs=""
  for j in range(len(s)):
    cs+=s[j]
    if cs==key:
      cnt+=1
print(cnt)

      