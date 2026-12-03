
def find_squares(map, trees):
    squares = []
    for i in range(len(map)):
            for j in range(len(map[0])):
                if (i, j) in trees:
                    # print(i, j)
                    for k in range(j+1, len(map[0])):
                        if (i, k) in trees:
                            dist = k-j
                            # print(i, k)
                            # print(dist)
                            if (i+dist, j) in trees and (i+dist, k) in trees:
                                square = [(i, j), (i, k), (i+dist, j), (i+dist, k)]
                                # print(square)
                                squares.append(square)
    return squares

def find_squares_all(map, trees):
    squares = set()

    for i, j in trees:
        for k, l in trees:
            if (i, j) == (k, l):
                continue

            dist1 = k - i
            dist2 = l - j

            for di, dj in [(dist2, -dist1), (-dist2, dist1)]:
                corner3 = (i + di, j + dj)
                corner4 = (k + di, l + dj)

                if corner3 in trees and corner4 in trees:
                    square = tuple(sorted([
                        (i, j), (k, l),
                        corner3, corner4
                    ]))

                    squares.add(square)

    return list(squares)

def solution1(input_filename):
    map = []
    with open(input_filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.rstrip("\n")
            map.append(line)
    
    trees = []
    for i in range(len(map)):
        for j in range(len(map[0])):
            if map[i][j] == '#':
                trees.append((i, j))
    
    squares = find_squares(map, trees)
    
    print(len(squares))
    

def solution2(input_filename):
    map = []
    with open(input_filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.rstrip("\n")
            map.append(line)
    
    trees = []
    for i in range(len(map)):
        for j in range(len(map[0])):
            if map[i][j] == '#':
                trees.append((i, j))
    
    squares = find_squares_all(map, trees)
    print(len(squares))

    
print('--------Part 1 Example---------')
solution1('input1.txt')

print('--------Part 1 Actual---------')
solution1('input2.txt')

print('--------Part 2 Example---------')
solution2('input1.txt')

print('--------Part 2 Actual---------')
solution2('input2.txt')
    