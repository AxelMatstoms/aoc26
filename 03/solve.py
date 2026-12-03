def solve_p1(path):
    with open(path) as f:
        grid = [line.strip() for line in f]

    w, h = len(grid[0]), len(grid)

    n = 0
    for y0 in range(h):
        for x0 in range(w):
            if grid[y0][x0] != "#":
                continue

            max_size = min(h - y0, w - x0)
            for s in range(1, max_size):
                y1 = y0 + s
                x1 = x0 + s

                n += grid[y0][x1] == "#" and grid[y1][x0] == "#" and grid[y1][x1] == "#"

    return n


def solve_p2(path):
    with open(path) as f:
        grid = [line.strip() for line in f]

    w, h = len(grid[0]), len(grid)

    def inside(x, y):
        return x >= 0 and y >= 0 and x < w and y < h

    # Find all squares, including rotated ones, in O(my god) time
    n = 0
    for y0 in range(h):
        for x0 in range(w):
            if grid[y0][x0] != "#":
                continue

            max_dy = h - y0
            max_dx = w - x0
            for dy in range(max_dy):
                for dx in range(1, max_dx):
                    x1, y1 = x0 + dx, y0 + dy
                    x2, y2 = x1 - dy, y1 + dx
                    x3, y3 = x2 - dx, y2 - dy

                    if not (inside(x1, y1) and inside(x2, y2) and inside(x3, y3)):
                        continue

                    n += grid[y1][x1] == "#" and grid[y2][x2] == "#" and grid[y3][x3] == "#"
    return n


def main():
    assert solve_p1("example") == 1
    assert solve_p1("example2") == 2
    assert solve_p1("example3") == 5
    assert solve_p1("example4") == 30
    print(solve_p1("input"))

    assert solve_p2("example") == 1
    assert solve_p2("example5") == 1
    assert solve_p2("example6") == 6
    assert solve_p2("example7") == 5
    assert solve_p2("example8") == 196
    print(solve_p2("input"))


if __name__ == "__main__":
    main()
