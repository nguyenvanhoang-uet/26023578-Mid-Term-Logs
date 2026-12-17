l=['A','B','C','D']
op=[]
for lab in l:
  text=input().strip()
  op.append((text,lab))

op.sort(key=lambda x:(x[0][0].lower(),x[0]))
res=[item[1] for item in op]
print(" ".join(res))