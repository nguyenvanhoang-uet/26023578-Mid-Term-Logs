n= int(input())
b=[]
a=list(map(int,input().split()))
for i in range(len(a)):
  if a[i]==7:
    b.append(i)
b.sort(reversed=True)
if b:
  print(*b)
else:
  print("Not found")