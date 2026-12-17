a = int(input())
arr = [input() for i in range(a)]
for i in arr:
    print(i[0]+i[-1])