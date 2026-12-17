a=eval(input())
b=[]
for i in range(len(a)):
  s=a[i]
  for j in range(len(s)):
    b.append(s[j])
print(*b)