def solve():
    N = int(input())
    left, right = 10000, -10000
    up, down = -10000, 10000
    for _ in range(N):
        i, j = map(int, input().split())
        left = min(left, i)
        right = max(right, i)
        up = max(up, j)
        down = min(down, j)

    answer = (up - down) * (right - left)
    print(answer)
    return


if __name__ == '__main__':
    solve()
