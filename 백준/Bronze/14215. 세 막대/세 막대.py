a, b, c = map(int, input().split())
m = max(a, b, c)
rest = a + b + c - m
if m >= rest:
    m = rest - 1
print(rest + m)