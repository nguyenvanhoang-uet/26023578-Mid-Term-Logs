def is_isomorphic(a: str, b: str) -> bool:
    for i in range(len(a)):
      if a.find(a[i])!=b.find(b[i]):
        return False
    return True

a, b = input().split()
print(is_isomorphic(a, b))