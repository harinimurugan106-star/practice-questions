n = int(input())
a = list(map(int, input().split()))
best = count = 1
start = best_start = 1

for i in range(1, n):
    if a[i] > a[i - 1]:
        count += 1
    else:
        count = 1
        start = i + 1
    if count > best:
        best = count
        best_start = start

print(best, best_start)
