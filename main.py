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

day1()