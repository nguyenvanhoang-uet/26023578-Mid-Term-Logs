n=int(input())
flag=False
for i in range(0,100000):
  res= n+(i*i)
  if res**0.5==int(res):
    flag=True
    print("YES")
if flag==False:
  print("NO")