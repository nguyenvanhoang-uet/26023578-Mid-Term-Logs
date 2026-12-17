def check(s):
  stack=[]
  m={')':'(',']':'[','}':'{'}
  for c in s:
    if c in m.values():
      stack.append(c)
    elif c in m:
      if not stack or stack.pop() != m[char]:
        return "NO"
  return "YES" if not stack else "NO"
s=input().strip()
print(check(s))