# Maybe there's a faster way to find what they're 
# looking for: identify the three most common IDs 
# in the list. For example:

from collections import Counter
import sys

def open_file(filename) -> list[int]:
    with open(filename, "r") as f:
        lines = [int(line.strip()) for line in f]
    return lines

def main():
    if len(sys.argv) > 1:
        print(f"Received arguments: {sys.argv[1:]}")
    else:
        print("No arguments provided.")

    input = []
    for arg in range(1,len(sys.argv)):
        input = open_file(arg)
    
    
    return

if __name__ == "__main__":
    main()