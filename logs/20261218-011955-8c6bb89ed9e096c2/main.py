s=input().strip()
sn=""
tong=0
l=0
for i in range(len(s)):
  if '0'<= s[i] <= '9':
    sn+=s[i]
  else:
    if sn:
      num=int(sn)
      tong+=num
      l+=1
      sn=""
if sn:
  num=int(sn)
  tong+=num
  l+=1
print(tong,tong/l)
    