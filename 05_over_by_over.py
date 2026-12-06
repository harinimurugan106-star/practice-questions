balls = input().split()
total = wickets = runs = legal = over = 0
over = 1

for ball in balls:
    if ball == "Wd" or ball == "Nb":
        total += 1
        runs += 1
    else:
        legal += 1
        if ball == "W":
            wickets += 1
        else:
            total += int(ball)
            runs += int(ball)
        if legal == 6:
            print(f"Over {over}: {runs} runs, Score {total}/{wickets}")
            over += 1
            runs = legal = 0

if legal or runs:
    print(f"Over {over} ({legal} balls): {runs} runs, Score {total}/{wickets}")
