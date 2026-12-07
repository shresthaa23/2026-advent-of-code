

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
                    if (trees[right][j] == '#' and trees[i][down] == '#' and trees[right][down] == '#'):
                        count += 1
                        squares.add((i, j, add))

    return count, squares

def main():
    trees = read_file()
    count, squares = count_normal_squares(trees)

    


    print(count)
    print(squares)
    
if __name__ == "__main__":
    main()