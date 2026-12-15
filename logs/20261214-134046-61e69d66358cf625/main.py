a=eval(input())
b=eval(input())
for k,v in b.items():
  if k in a:
    a[k]+=v
  else:
    a[k]=v
for i in range(a.len()):
  for j in range(i+1,a.len()):
    if a[j]<a[j-1]:
      a[j],a[j-1]=a[j-1],a[j]
print(a)