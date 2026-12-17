a=list(map(int,input().split()))
if not a:
  print()
else:
  b=[a[0]]
  best=[a[0]]
  for i in range(1,len(a)):
    if a[i]>=a[i-1]:
      b.append(a[i])
      if len(b)>len(best):
        best=b
    else:
      b=[a[i]]
print(*best)