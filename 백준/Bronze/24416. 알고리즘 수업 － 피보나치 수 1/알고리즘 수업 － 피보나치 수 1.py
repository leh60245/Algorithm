def solve():
    N = int(input())
    arr = [0] * N
    arr[0] = arr[1] = 1
    for n in range(2, N):
        arr[n] = arr[n - 1] + arr[n - 2]
    print(arr[N - 1], N - 2)

    return


if __name__ == '__main__':
    solve()
