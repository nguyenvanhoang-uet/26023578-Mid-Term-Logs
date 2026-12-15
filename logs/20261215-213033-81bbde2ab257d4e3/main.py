n=int(input())
namelist=[]
for i in range(n):
  name=input().strip()
  namelist.append(name)
if namelist[0]=="Nemo":
  print(f'{namelist[-1]} and {namelist[1]}')
elif namelist[-1]=="Nemo":
  print(f'{namelist[-2]} and {namelist[0]}')
else:
  for i in range(len(namelist)):
    if namelist[i]=="Nemo":
      print(f'{namelist[i-1]} and {namelist[i+1]}')