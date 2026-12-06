def solve():
    n, m = map(int, input().split())
    arr1 = set()
    arr2 = set()
    for _ in range(n):
        arr1.add(input())
    for _ in range(m):
        arr2.add(input())

    arr = arr1 & arr2
    arr = sorted(list(arr))
    print(len(arr))
    for v in arr:
        print(v)
    return


if __name__ == '__main__':
    solve()
