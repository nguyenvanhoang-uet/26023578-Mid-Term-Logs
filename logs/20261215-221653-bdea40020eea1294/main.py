s=input().strip()
key=input().strip()
cnt=0
for i in range (len(s)-len(key)+1):
  cs=""
  for j in range(i,i+len(key)):
    cs+=s[j]
    if cs==key:
      cnt+=1
print(cnt)

      