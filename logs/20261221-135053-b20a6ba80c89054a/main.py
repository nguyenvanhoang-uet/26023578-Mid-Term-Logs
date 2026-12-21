a=float(input())
b=float(input())
if a!=0:
  if b!=0:
    x=-b/a
    print(f"{x:.2f}")
  else:
    y=0.00
    print(f"{y:.2f}")
else:
  if b!=0:
    print("Vo nghiem")
  else:
    print("Vo so nghiem")