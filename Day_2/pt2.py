# Evan Inrig
# December 5th, 2026
# pt2.py

import sys

def open_file(filename) -> str:
    with open(filename, "r") as f:
        lines = f.read()
    return lines

def calc_dis(dist) -> int:
    ret = 1

    #starting value 'r': 1
    prev = 1

    for num in dist:
        dis = (num - prev)
        if dis == 0:
            dis += 6
        elif dis < 0:
            print(f'going from {prev} to {num}, {ret} + {dis + 6}')
            dis += 6
        ret += dis
        prev = num
    return ret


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
    
    mnemo_list = []
    for i in range(len(input) - 1):
        mnemo = map[input[i]]
        mnemo_list.append(mnemo)
    
    ret_list = sorted(mnemo_list, reverse=True)
    print(calc_dis(ret_list))
    print(len(ret_list) * 6)
    return 0

if __name__ == "__main__":
    main()