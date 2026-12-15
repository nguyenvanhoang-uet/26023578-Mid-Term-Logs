def  count_occurrences(arr: list, x: int) -> int:
  cnt=0
  for i in arr:
    if i==x:
      cnt+=1
  return cnt
a=list(map(int,input().split()))
x=int(input())
print(count_occurrences(a, x))