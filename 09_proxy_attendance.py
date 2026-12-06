n = int(input())
rolls = list(map(int, input().split()))
seen = set()
proxy = 0

for x in rolls:
    if x < 1 or x > n or x in seen:
        proxy += 1
    else:
        seen.add(x)

absent = [str(i) for i in range(1, n + 1) if i not in seen]
print("Absent:", " ".join(absent) if absent else "none")
print("Proxy:", proxy)
