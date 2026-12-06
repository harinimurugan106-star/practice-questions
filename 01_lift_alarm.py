c = int(input())
n = int(input())
w = list(map(int, input().split()))
t = count = 0

for x in w:
    if t + x > c:
        break
    t += x
    count += 1

if count == n:
    print("ALL IN", t)
else:
    print(count, t, "WAITING", n - count)
