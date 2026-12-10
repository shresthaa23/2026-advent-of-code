

def read_file():
    barcodes = []
    
    # with open ("src/advent/day4/example.txt", "r", encoding="utf-8") as f:
    with open ("src/advent/day4/input.txt", "r", encoding="utf-8") as f:
        for line in f:
            barcodes.append(line.strip())
    return barcodes

def read_file_string():
    barcodes = ""
    # with open ("src/advent/day4/example.txt", "r", encoding="utf-8") as f:
    with open ("src/advent/day4/input.txt", "r", encoding="utf-8") as f:
        for line in f:
            barcodes += line.strip()
    return barcodes

def checking(barcode, num):
    check = [None] * num
    for i, code in enumerate(barcode):
        if code == '?':
            continue

        pos = i % num
        if check[pos] == None:
            check[pos] = code
        elif check[pos] != code:
            return False
    return True

def check_num(barcode):
    for i in range(1, len(barcode)):
        res = checking(barcode, i)
        if res:
            return i

    return len(barcode)


def main():
    # barcodes = read_file()
    barcodes = read_file_string()
    count = 0
    codes = {}

    for barcode in barcodes:
        line = 0

        if barcode in codes:
            line += codes[barcode]
        else:
            line += check_num(barcode)

        if line == 0:
            count += 1
        else:
            count += line

    

    print(f"the final result is {count}")
    print(f"the actual final result is {check_num(barcodes)}")

                
if __name__ == "__main__":
    main()
