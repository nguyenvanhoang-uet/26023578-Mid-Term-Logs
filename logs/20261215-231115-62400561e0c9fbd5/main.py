a=eval(input())
b=eval(input())
c=[]
print(a)
print(b)
for i in range(len(b)):
  minl=0
  for j in range(len(a)):
    if b[j][0]<=a[i] and b[j][1]>=a[i]:
      minc=b[j][1]-b[j][0]+1
      minl=min(minl,minc)
  c.append(minl)
print(c)
      