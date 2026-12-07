

def read_file():
    with open ("src/advent/day3/input.txt", "r", encoding="utf-8") as f:
        line_count = sum(1 for _ in f)
    
    trees = [[0 for _ in range(line_count + 1)] for _ in range(line_count + 1)]

    # with open ("src/advent/day3/example.txt", "r", encoding="utf-8") as f:
    with open ("src/advent/day3/input.txt", "r", encoding="utf-8") as f:
        for i, line in enumerate(f):
            for j, tree in enumerate(line.strip()):
                trees[i][j] = tree

        return trees

def count_normal_squares(trees):
    count = 0
    squares = set()

    for i in range(len(trees)):
        for j in range(len(trees[0]) - 1):
            if trees[i][j] == '#':
                right_diff = len(trees) - i
                down_diff = len(trees[0]) - j
                for add in range(1, min(right_diff, down_diff)):
                    right = add + i
                    down = add + j
                    # print((i, j), (right, j), (i, down), (right, down))
                    if (trees[right][j] == '#' and trees[i][down] == '#' and trees[right][down] == '#' and (i, j) not in squares):
                        count += 1
                        squares.add((i, j, add))

    return count, squares

def main():
    trees = read_file()
    # count, squares = count_normal_squares(trees)

    squares = set()
    rows = len(trees)
    cols = len(trees[0])
    for i in range(rows - 1):
        for j in range(cols):
            if trees[i][j] == '#':

                for d in range(-rows, rows):
                    for r in range(-cols, cols):
                        if d == 0 and r == 0:
                            continue
                        valid = True
                        corners = []
                        corners.append((i, j))
                        corners.append((i + d, j + r))
                        corners.append((i + r, j - d))
                        corners.append((i + r + d, j + r - d))
                        square = tuple(sorted(corners))

                        for row, col in corners:
                            if row < 0 or row >= rows or col < 0 or col >= cols:
                                valid = False
                        if valid:
                            counter = True
                            for row, col in corners:
                                if trees[row][col] != '#':
                                    counter = False

                            if counter:
                                squares.add(square)
              
              
    print(len(squares))
    # print(squares)
    
if __name__ == "__main__":
    main()

    # down 1 right 2
    # down 2 left 1
    # down 3 right 1

    # d1r1, d1l1, d2r0
    # d1r2, d2l1, d2r1
    # d2r4, d4l2, d6r2
    # ----, ----, d = adding each r = difference

    # d1l1 d1r1 d2l0
    # d1l3 d3r1 d4l2
    # ----, ----, d = adding each r = difference
