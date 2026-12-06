p = int(input())
n = int(input())
words = input().split()
seen = set()
last = best = ""
lost = False

for i, word in enumerate(words):
    w = word.lower()
    if len(w) < 3:
        reason = "TOO SHORT"
    elif i > 0 and w[0] != last[-1]:
        reason = "WRONG START"
    elif w in seen:
        reason = "REPEATED"
    else:
        reason = ""

    if reason:
        print(f"Player {i % p + 1} loses at turn {i + 1}: {reason}")
        lost = True
        break
    seen.add(w)
    last = w
    if len(word) > len(best):
        best = word

if not lost:
    print(f"No one lost. Longest word: {best}")
