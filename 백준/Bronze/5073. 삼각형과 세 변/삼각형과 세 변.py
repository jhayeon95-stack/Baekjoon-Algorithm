while True:
    a, b, c = map(int, input().split())
    if a == 0 and b == 0 and c == 0:
        break
    m = len(set([a, b, c]))
    if max(a, b, c) >= a + b + c - max(a, b, c):
        print("Invalid")
    elif m == 1:
        print("Equilateral")
    elif m == 2:
        print("Isosceles")
    else:
        print("Scalene")