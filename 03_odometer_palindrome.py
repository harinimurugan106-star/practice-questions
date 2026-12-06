t = int(input())

for _ in range(t):
    old = int(input())
    num = (old + 1) % 1000000
    km = 1

    while True:
        s = f"{num:06d}"
        same = True
        for i in range(3):
            if s[i] != s[5 - i]:
                same = False
                break
        if same:
            print(s, km)
            break
        num = (num + 1) % 1000000
        km += 1
