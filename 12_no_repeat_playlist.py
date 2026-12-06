n = int(input())
songs = input().split()
start = best_start = best = 0
last = {}

for i, song in enumerate(songs):
    s = song.lower()
    if s in last and last[s] >= start:
        start = last[s] + 1
    last[s] = i
    if i - start + 1 > best:
        best = i - start + 1
        best_start = start

print(best)
print(*songs[best_start:best_start + best])
