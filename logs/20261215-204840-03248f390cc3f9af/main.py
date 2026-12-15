def bubble_sort (arr:list) -> list:
  for i in range(len(arr)):
    for j in range(i,len(arr)-i-1):
      if a[j]>a[j-1]:
        a[j],a[j-1]=a[j-1][j]
  return arr
a=list(map(int,input().split()))
print( bubble_sort (a))

