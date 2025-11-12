n = int(input())
s = [[int(i) for i in input().split()] for j in range(n)]
sss = list(s)
mm = int(input())
ss = [[ None for i in range(n)] for j in range(n)]
for k in range(mm - 1):
    for i in range(n):
        for j in range(n):
            ss[i][j] = sum(sss[i][y] * s[y][j] for y in range(n))
    sss = [[ i for i in j] for j in ss]


for i in range(n):
     print(*ss[i])# nana
# nana
