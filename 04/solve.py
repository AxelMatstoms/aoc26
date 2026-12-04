from itertools import batched


def solve_p1(path):
    with open(path) as f:
        codes = [line.strip() for line in f]

    res = 0
    for code in codes:
        for k in range(1, len(code) + 1):
            match = [set() for _ in range(k)]
            for chunk in batched(code, k):
                for ch, pos in zip(chunk, match):
                    pos.add(ch)
            if all(len(pos) <= 1 + ("?" in pos) for pos in match):
                res += k
                break

    return res


def solve_p2(path):
    with open(path) as f:
        codes = [line.strip() for line in f]

    res = 0
    code = "".join(codes)
    for k in range(1, len(code) + 1):
        match = [set() for _ in range(k)]
        for chunk in batched(code, k):
            for ch, pos in zip(chunk, match):
                pos.add(ch)
        if all(len(pos) <= 1 + ("?" in pos) for pos in match):
            res += k
            break

    return res


def main():
    assert solve_p1("example") == 16
    print(solve_p1("input"))

    assert solve_p2("example2") == 16
    print(solve_p2("input"))


if __name__ == "__main__":
    main()
