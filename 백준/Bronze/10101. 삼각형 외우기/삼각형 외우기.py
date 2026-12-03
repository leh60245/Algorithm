def solve():
    arr = []
    tmp = set()
    for _ in range(3):
        v = int(input())
        arr.append(v)
        tmp.add(v)

    if sum(arr) != 180:
        print("Error")
        return

    if len(tmp) == 1:
        print("Equilateral")
    elif len(tmp) == 2:
        print("Isosceles")
    else:
        print("Scalene")
    return


if __name__ == '__main__':
    solve()
