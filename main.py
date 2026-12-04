import heapq

def day1():
    with open("1.txt", "r", encoding="utf-8") as f:
        lines = [line.strip() for line in f if line.strip()]

    hashmap = {}

    n = 3

    for i in lines:
        hashmap[i] = hashmap.get(i, 0) + 1
    
    top_n = sorted(hashmap.items(), key=lambda item: (item[1], item[0]), reverse=True)[-n:]

    result = 1
    for i in top_n:
        result *= int(i[0])
    print(result)


def day2():
    program = "bvbbobyyvvrbbbyvoyrvoyrybrvyrrryrbyyyvbbyvyvyyvbvvrvyyyyvrvyyvvvyoobyovyyyrvoyorbrbvvoobbbrvbbroovvovrrorbyryybbvorbbbyrryrrybvrvrvyrrvyrvbbrrobvrybovvvrrvyrybbroyrvrvovyvbororrbrybvyyvvvoybbvvybrbvvvryyrvrvbrvbybobyroyovroovyvrvbyvbobryvoybvvvoobbbrvbovyobvobyvvvybyrvvbrrbbvyryobboybrovvrvyvvybbvrrvyyvrbvyyvvyvbovobbyyyvyvvbbybrvvyrrbbbbyyyvbbbyvyobybvvvrybrbvbvvyvyobybbvooovvrbvrbrrbvvoborroorvybyvvvvvryvovovoyvbvbyvobrvvyoyvbrrbvvryyybybybvvrbrbvyoyvovrbyvyrrbybyorvybbovyrybvybrvbobvryooyrbbobrybovvvbbvvvbrrrvyvyrrvrrrrryvryvbbrrvbrbrrobrvyybvbovbrbvvrybybbvvbvbbybvoyovrvrvvbrovbrvyovobvvroboyyvyvvyvooboyyryvyvoyvyvobvoorvbybyovvybbyvyryvyvvvrbbvvrryrvyrbvybvbvyvoobvvrvvvyyorovbyvrvrvorovbrrovbyvvrryvyovrovoyyrryyyvoyrvybbvroyyyvvybyvbvovooyvvyybooovvobyoyvyobyovrrbvbbybrbvyybvrvbovvvvvbrvvvvvbrbvvorvvbbbvvboryvvvbvvybovyvbvyrbryyvrvrvryobvbvororvvvrovyyrvybobbvrrobbyrvbbvoyyrbyyrvvryvroybr"

    frequency_table = {
        "r": 0,
        "o": 0,
        "y": 0,
        "g": 0,
        "b": 0,
        "v": 0,
    }

    for i in program:
        frequency_table[i] += 1

    new_program = "r" * frequency_table["r"]

    for i in reversed(frequency_table):
        if i == "r": break
        new_program += i * frequency_table[i]

    travel_array = [
        [6, 1, 2, 3, 4, 5],
        [5, 6, 1, 2, 3, 4],
        [4, 5, 6, 1, 2, 3],
        [3, 4, 5, 6, 1, 2],
        [2, 3, 4, 5, 6, 1],
        [1, 2, 3, 4, 5, 6]
    ]

    index_code = {
        "r": 0,
        "o": 1,
        "y": 2,
        "g": 3,
        "b": 4,
        "v": 5, 
    }
    current = "r"

    total = 0

    for i in range(len(new_program)):
        next = new_program[i]

        next_ind = index_code[next]
        current_ind = index_code[current]

        total += travel_array[current_ind][next_ind]
        current = next
    print(total)


def day3():
    with open("3.txt", "r", encoding="utf-8") as f:
        lines = [list(line) for line in f.read().splitlines()]

    trees = set()

    for y in range(len(lines)):
        for x in range(len(lines[y])):
            if lines[y][x] == "#":
                trees.add((x, y))

    total = 0

    for x1, y1 in trees:
        for x2, y2 in trees:
            dx = x2 - x1
            dy = y2 - y1
            
            if dx == 0 and dy == 0:
                continue

            c = (x1 - dy, y1 + dx)
            d = (x2 - dy, y2 + dx)

            if c in trees and d in trees:
                total += 1

            c = (x1 + dy, y1 - dx)
            d = (x2 + dy, y2 - dx)

            if c in trees and d in trees:
                total += 1

    print(total // 8)


def day4():
    with open("4.txt", "r", encoding="utf-8") as f:
        lines=f.read().splitlines()

    lines = "".join(lines)
    total = 0

    # Part one
    """for barcode in lines:
        n = len(barcode)

        for k in range(1, n+1):
            hashmap = {}

            valid = True

            for i, char in enumerate(barcode):
                if char == "?":
                    continue

                pos = i % k

                if pos in hashmap and hashmap[pos] != char:
                    valid = False
                    break

                hashmap[pos] = char

            if valid:
                total += k
                break"""

    # Part 2
    n = len(lines)
    
    for k in range(1, n+1):
        hashmap = {}

        valid = True

        for i, char in enumerate(lines):
            if char == "?":
                continue

            pos = i % k

            if pos in hashmap and hashmap[pos] != char:
                valid = False
                break

            hashmap[pos] = char

        if valid:
            total += k
            break

    print(total)


day4()