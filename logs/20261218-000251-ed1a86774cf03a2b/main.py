a=eval(input())
b=[]
for i in range(len(a)):
  cnt=0
  for j in range(i,len(a)):
    if a[j]<a[i]:
      cnt+=1
  b.append(cnt)
print(b)
    