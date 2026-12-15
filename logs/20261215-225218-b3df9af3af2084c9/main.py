s=input().strip()
k=int(input())
n=len(s)
r=n-k
stack=[]
for i in s:
  while r>0 and stack and stack[-1]< i:
    stack.pop()
    r-=1
  stack.append(i)
for i in stack:
  print(i,end='')