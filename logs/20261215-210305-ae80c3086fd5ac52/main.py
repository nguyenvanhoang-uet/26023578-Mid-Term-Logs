def tim(arr):
  d={}
  for i in range(len(arr)):
    if  arr[i] not in d:
      d[arr[i]]=1
    else:
      d[arr[i]]+=1
  maxcnt=float('-inf')
  maxval=float('-inf')
  for k,v in d.items():
    if v > maxcnt:
      maxcnt=v
      maxval=k
  return print(f"{maxval} xuat hien nhieu nhat, som nhat, {maxcnt} lan")
a=list(map(int,input().split()))
tim(a)
    
