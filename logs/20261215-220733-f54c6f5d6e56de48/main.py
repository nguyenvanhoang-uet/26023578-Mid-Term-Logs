n= int(input())
b=[]
a=list(map(int,input().split()))
for i in range(len(a)):
  if a[i]==7:
    b.append(i)
if b:
  print(*(b.sort()))
else:
  print("Not found")