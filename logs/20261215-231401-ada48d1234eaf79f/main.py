a=eval(input())
b=eval(input())
c=[]
for i in range(len(b)):
  minl=float('inf')
  for j in range(len(a)):
    if a[j][0]<=b[i] and a[j][1]>=b[i]:
      minc=a[j][1]-a[j][0]+1
      minl=min(minl,minc)
  if minl==float('inf'):
    c.append(-1)
  else:
    c.append(minl)
print(c)
      