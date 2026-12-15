def binary_search(arr ,left,right,target):
  while left<= right:
    mid =(left+right)//2
    if arr[mid]==target:
      return mid+1
    elif arr[mid]> target:
      right=mid-1
    else:
      left=mid+1
  return -1
a=list(map(int,input().split()))
target=int(input())
left=0
right=len(a)-1
print(binary_search(a,left,right,target))