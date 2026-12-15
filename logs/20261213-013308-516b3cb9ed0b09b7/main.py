n=int(input())
s=input().strip()
if s=='L':
  k=(n+1)//2
  m=k+(k+5) //12
  print(2*m-1)
else:
  k=n//2
  m=k+(k-1)//12
  print(2*m)
