n = int(input())
a = list(map(int, input().split()))
total = sum(a)

if total % n:
    print(-1)
else:
    avg = total // n
    extra = moves = 0
    for x in a:
        extra += x - avg
        moves += abs(extra)
    print(moves)
