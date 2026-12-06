s = input()
best = start = count = 0

for i in range(len(s)):
    if s[i] == "0":
        count += 1
        if count == 1:
            pos = i + 1
        if count > best:
            best, start = count, pos
    else:
        count = 0

print("ALL LIT" if best == 0 else f"{best} {start}")
