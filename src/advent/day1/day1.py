
def read_file():
    total = 0
    freq = {}

    # with open ("src/advent/day1/example.txt", "r", encoding="utf-8") as f:
    with open ("src/advent/day1/input.txt", "r", encoding="utf-8") as f:
        for line in f:
            value = int(line.strip())
            freq[value] = freq.get(value, 0) + 1
            total += 1

    return freq, total

def bucket_sort(freq: dict[int, int], total: int) -> list[list[int]]:
    buckets = [[] for _ in range(total + 1)]
    for key, value in freq.items(): 
        buckets[value].append(key)

    return buckets

def get_common(buckets: list[list[int]], count: int, reverse=False):
    result = []
    values = reversed(buckets) if reverse else buckets
    for val in values:
        for num in val:
            result.append(num)
            if len(result) == count:
                return result
 
def main():
    freq, total = read_file()
    buckets = bucket_sort(freq, total)
    most = get_common(buckets, 3, reverse=True)
    least = get_common(buckets, 3)

    most_result = 1
    least_result = 1

    for val in most:
        most_result *= val

    for val in least:
        least_result *= val

    print(f"Most common: {most} => {most_result}")
    print(f"Least common: {least} => {least_result}")

if __name__ == "__main__":
    main()