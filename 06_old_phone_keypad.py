groups = ["abc", "def", "ghi", "jkl", "mno", "pqrs", "tuv", "wxyz"]
key = {" ": "0"}

for n in range(8):
    for i in range(len(groups[n])):
        key[groups[n][i]] = str(n + 2) * (i + 1)

presses = []
seconds = 0
previous = ""
for ch in input().lower():
    p = key[ch]
    presses.append(p)
    seconds += len(p)
    if previous == p[0]:
        seconds += 2
    previous = p[0]

print(" ".join(presses))
print(seconds)
