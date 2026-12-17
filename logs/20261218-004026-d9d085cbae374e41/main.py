a=list(map(int,input().split()))
for i in range(0,len(a),2):
  minval=i
  for j in range(i+2,len(a),2):
    if a[j]<a[i]:
      minval=j
  a[i],a[minval]=a[minval],a[i]
print(a)