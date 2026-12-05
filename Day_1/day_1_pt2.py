# Maybe there's a faster way to find what they're 
# looking for: identify the three most common IDs 
# in the list. For example:

from collections import Counter
import sys
from math import prod

def open_file(filename) -> list[int]:
    with open(filename, "r") as f:
        lines = [int(line.strip()) for line in f]
    return lines

def main():
    if len(sys.argv) != 3:
        print("Format: [file_name] [num_k]")
        return -1
    #argv 1 is filename
    filename = sys.argv[1]

    #ensure k is valid
    try:
        k = int(sys.argv[2])
    except ValueError:
        print("k must be an integer")
    
    #ensure proper file insert
    try:
        input = open_file(filename)
    except IndexError:
        print("Format: [file_name] [num_k]")
        return -1

    #ensure k is valid num
    assert k < len(input) and k > 0, "num_k must be a valid number"

    count = Counter(input)
    #argv 2 is num most frequent to return
    try:
        int(sys.argv[2])
    except IndexError:
        print("Format: [file_name] [num_k]")
        return -1
    except ValueError:
        print("Invalid integer")
        return -1
    
    # gives ordered top elements
    top_k = Counter(input).most_common()
    bottom_k = []
    for i in range(k):
        bottom_k.append(top_k[len(top_k) - 1 - i])
    print(f'Bottom {k}: {bottom_k}')
    print(prod(number for number, _count in bottom_k))
    
    return 0

if __name__ == "__main__":
    main()