n, budget = map(int, input().split())
a = list(map(int, input().split()))
frequency = {0: 1}
first = {0: 0}
total = count = longest = 0

for i, x in enumerate(a, 1):
    total += x
    need = total - budget
    if need in frequency:
        count += frequency[need]
        longest = max(longest, i - first[need])
    if total not in frequency:
        frequency[total] = 0
        first[total] = i
    frequency[total] += 1

print(f"{count} {longest}" if count else "NO STREAK")
