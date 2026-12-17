h, m = map(int,input().split())
a = int(input())
m += a
h = h + m//60
m = m % 60
h = h % 24
print(h,m)