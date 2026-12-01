from collections import Counter


def solve_p1(path):
    with open(path) as f:
        ids = [int(line) for line in f]
    
    a, b, c = [x for x, n in Counter(ids).most_common(3)]
    
    return a * b * c


def solve_p2(path):
    with open(path) as f:
        ids = [int(line) for line in f]
    
    a, b, c = [x for x, n in Counter(ids).most_common(None)[-3:]]
    
    return a * b * c


def main():
    assert solve_p1("example") == 186276
    print(solve_p1("input"))

    assert solve_p2("example") == 193050
    print(solve_p2("input"))


if __name__ == "__main__":
    main()
