T = int(input())
for _ in range(T):
    arr = list(map(int, input().split()))
    dd = (arr[0]-arr[3])**2 + (arr[1]-arr[4])**2
    if arr[0]==arr[3] and arr[1]==arr[4] and arr[2]==arr[5]:
        print(-1)
    elif dd == (arr[2]+arr[5])**2:
        print(1)
    elif dd == (arr[2]-arr[5])**2:
        print(1)
    elif dd > (arr[2]-arr[5])**2 and dd < (arr[2]+arr[5])**2:
        print(2)
    else:
        print(0)