A = list(map(int,input().split()))
result = 0
for x in A:
    result += x * x
print(result % 10)