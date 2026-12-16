n, x = map(int, input().split())
arr = list(map(int, input().split()))
for num in arr:
    if x > num:
        print(num,end = " ")