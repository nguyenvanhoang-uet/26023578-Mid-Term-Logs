a=eval(input())
b=eval(input())
d={}
for k,v in a.items():
  if k not in b:
    d[k]=v
  else:
    d[k]+=v
print(dict(sorted(d.items())))