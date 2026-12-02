
order = {
    'r': 0,
    'o': 1,
    'y': 2,
    'g': 3,
    'b': 4,
    'v': 5 
}

def solution1(input_filename):
    with open(input_filename, "r", encoding="utf-8") as file:
        for line in file:
            code = line.rstrip("\n")
    
    # print(f'Code: {code}')
    
    previous = 'r'
    distance = 0
    for c in code:
        # print(previous, c)
        if c == previous:
            # print(6)
            distance += 6
        else:
            if order[previous] < order[c]:
                new_step = order[c] - order[previous]
            elif order[previous] > order[c]:
                new_step = 6 - (order[previous]-order[c])
            # print(new_step)
            previous = c
            distance += new_step
    
    print(distance)
    

def solution2(input_filename):
    with open(input_filename, "r", encoding="utf-8") as file:
            for line in file:
                code = line.rstrip("\n")
    
    counts = {}
    for c in code:
        if c not in counts.keys():
            counts[c] = 1
        else:
            counts[c] += 1
    # print(counts)
    
    distance = 0
    previous = 'r'
    best_order = 'rvbgyo'
    for c in best_order:
        if c not in counts.keys(): continue
        if c == previous:
            new_step = 6
        else:
            if order[previous] < order[c]:
                new_step = order[c] - order[previous]
            elif order[previous] > order[c]:
                new_step = 6 - (order[previous]-order[c])
            # print(new_step)
            previous = c
        # print(c, new_step)
        distance += new_step + (counts[c]-1) * 6
        # print(distance)
        
    print(distance)

print('--------Part 1 Example---------')
solution1('input1.txt')

print('--------Part 1 Actual---------')
solution1('input2.txt')

print('--------Part 2 Example---------')
solution2('input1.txt')

print('--------Part 2 Actual---------')
solution2('input2.txt')
    
    