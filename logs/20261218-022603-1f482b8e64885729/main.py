a=list(map(int,input().split()))
b=list(map(int,input().split()))
tang=True
if len(a)>1 and a[0]>a[-1]:
  tang=False
elif len(b)>1 and b[0]>b[-1]:
  tang=False
i,j=0,0
c=[]
while i<len(a) and j<len(b):
  if tang:
    if a[i]<=b[j]:
      c.append(a[i])
      i+=1
    else:
      c.append(b[j])
      j+=1
  else:
    if a[i]>=b[j]:
      c.append(a[i])
      i+=1
    else:
      c.append(b[j])
      j+=1
c.extend(a[i:])
c.extend(b[j:])
print(*c)
