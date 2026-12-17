n,t=map(int,input().split())
a=[31,29,31,30,31,30,31,31,30,31]
if 1<=t<=12 and 1<=n<=a[t-1]:
  b=sum(a[:t-1])+n
  print(b)
else:
  print("Invalid")