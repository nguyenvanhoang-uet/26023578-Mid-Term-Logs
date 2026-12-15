a,b,c=map(int,input().split())
if (a<0) or (b<0) or (c<0):
  print("Khong phai tam giac")
else:
  if (a+b>c) and (a+c>b) and (b+c>a):
    if (a==b) and (b==c) and (a==c):
      print("Tam giac deu")
    elif (a==b) or (b==c) or (c==a):
      print("Tam giac can")
    else:
      print("Tam giac thuong")
  else:
    print("Khong phai tam giac")
  