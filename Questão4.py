N = int(input())

for i in range(N):
    for j in range(2*N - 1):
        if j >= N - 1 - i and j <= N - 1 + i:
            print("#", end="")
        else:
            print("⠀", end='')
    print()