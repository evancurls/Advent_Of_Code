# Evan Inrig
# December 5th, 2026
# pt1.py

import sys

def open_file(filename) -> str:
    with open(filename, "r") as f:
        lines = f.read()
    return lines

def main():
    if len(sys.argv) != 2:
        print("Format: [file_name]")
        return -1
    #argv 1 is filename
    filename = sys.argv[1]

    #roygbv
    map = {
        'r': 1,
        'o': 2,
        'y': 3,
        'g': 4,
        'b': 5,
        'v': 6,
    }
    #ensure proper file insert
    try:
        input = open_file(filename)
    except IndexError:
        print("Format: [file_name]")
        return -1

    res = 0
    prev_mnemo = 1
    for i in range(len(input) - 1):
        char = input[i]
        mnemo = map[char]
        dis = (mnemo - prev_mnemo)
        if dis <= 0:
            dis += 6
        print(f'prev_mnemo {prev_mnemo} mnemo {mnemo} and dis {dis}')
        prev_mnemo = mnemo
        res += dis
    
    print(res)
    return 0

if __name__ == "__main__":
    main()