a=eval(input())
b=[]
c=[]
for i in a:
  if i%2==0:
    b.append(int(i))
  else:
    c.append(int(i))
sorted(b)
sorted(c, reverse= True)
print(b)
print(c)
