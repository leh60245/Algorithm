def solve():
    N = int(input())
    cards = list(map(int, input().split()))
    M = int(input())
    queries = list(map(int, input().split()))

    info = dict()
    for v in cards:
        info[v] = info.get(v, 0) + 1

    for q in queries:
        if q not in info.keys():
            print(0, end=" ")
        else:
            print(info[q], end=" ")


if __name__ == '__main__':
    solve()
