def solve():
    arr = sorted(list(map(int, input().split())))
    answer = arr[0] + arr[1] + min(arr[2], arr[0] + arr[1] - 1)
    print(answer)
    return


if __name__ == '__main__':
    solve()
