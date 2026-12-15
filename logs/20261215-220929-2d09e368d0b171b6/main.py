try:
  n=int(input())
except:
  n=0
b=[]
a=list(map(int,input().split()))
for i in range(len(a)):
  if a[i]==7:
    b.append(i)
b.sort(reverse=True)
if b:
  print(*b)
else:
  print("Not found")