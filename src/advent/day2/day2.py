
WAYPOINTS = "roygbv"

def read_file():
    program = ""

    # with open ("src/advent/day2/example.txt", "r", encoding="utf-8") as f:
    with open ("src/advent/day2/input.txt", "r", encoding="utf-8") as f:
        for line in f:
            program += line

    return program

# r 1, o 5, y 6, g 2, b 1, v 1000 # for example 
def counts(program: str):
    freq = {}

    for prog in program:
        freq[prog] = freq.get(prog, 0) + 1
    
    return freq

# r 0, o 1, y 2, g 3, b 4, v 5 
def mapping():
    indexes = {}
    count = 0

    for wp in WAYPOINTS:
        indexes[wp] = count
        count += 1

    return indexes

def comp_dist(prog: str, indexes: dict[str, int]):
    dist = 0
    curr = ('r', 0)

    for wp in prog:
        next = (wp, indexes[wp])
        if next[1] <= curr[1]:
            updated = next[1] + 6
        else:
            updated = next[1]
        dist += updated - curr[1]
        curr = next
    
    return dist

def update_program(prog: str):
    freq = counts(prog)
    updated = "r" * freq['r']
    
    for wp in reversed(WAYPOINTS[1:]):
        updated += wp * freq.get(wp, 0)

    return updated

def main():
    prog = read_file()
    indexes = mapping()

    # part 1
    dist1 = comp_dist(prog, indexes)
    print("Distance for intial program:", dist1)

    # part 2
    dist2 = comp_dist(update_program(prog), indexes)
    print("Distance for updated program:", dist2)

if __name__ == "__main__":
    main()