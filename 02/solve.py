from collections import Counter


def solve_p1(path):
    with open(path) as f:
        program = f.read().strip()

    key = "roygbv"
    program = [key.index(ch) for ch in program]

    pos = 0
    for k in program:
        pm = pos % 6
        pos += (k - pm) % 6 or 6

    return pos


def solve_p2(path):
    with open(path) as f:
        program = f.read().strip()

    key = "roygbv"
    avail = Counter([key.index(ch) for ch in program])

    pos = 0
    for _ in range(len(avail)):
        pm = pos % 6
        k = next(km for k in range(pm, pm - 6, -1) if avail[(km := k % 6)])
        pos += ((k - pm) % 6 or 6) + 6 * (avail[k] - 1)
        avail[k] = 0
    return pos


def main():
    assert solve_p1("example") == 16
    assert solve_p1("example2") == 11
    assert solve_p1("example3") == 30
    assert solve_p1("example4") == 35
    print(solve_p1("input"))

    assert solve_p2("example5") == 32
    assert solve_p2("example6") == 33
    assert solve_p2("example7") == 55
    assert solve_p2("example8") == 103
    print(solve_p2("input"))


if __name__ == "__main__":
    main()
