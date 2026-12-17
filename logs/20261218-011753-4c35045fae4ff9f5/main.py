s=input().strip()
sn="0"
tong=0
l=0
for i in range(len(s)):
  if '0'<= s[i] <= '9':
    sn+=s[i]
  else:
    num=int(sn)
    tong+=num
    if num !=0:
      l+=1
    sn="0"
if sn:
  num=int(sn)
  tong+=num
  l+=1
print(tong,tong/l)
    