a=eval(input())
can=None
cnt=0
for num in a:
  if cnt==0:
    can=num
    cnt=1
  elif num==can:
    cnt+=1
  else:
    cnt-=1
if a and a.count(can)>len(a)//2:
  print(can)
else:
  print("not found")