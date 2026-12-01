

def solution1(input_filename):
    counts = {}
    with open(input_filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.rstrip("\n")
            if line not in counts.keys():
                counts[line] = 1
            else:
                counts[line] += 1
        
        keys_counts = []
        for key, count in counts.items():
            keys_counts.append((int(key), count))
        
        
        keys_counts = sorted(keys_counts, key=lambda x: x[1])
        
        sol = keys_counts[-1][0] * keys_counts[-2][0] * keys_counts[-3][0]
        print(f'Solution: {sol}')
                    
            
def solution2(input_filename):
    counts = {}
    with open(input_filename, "r", encoding="utf-8") as file:
        for line in file:
            line = line.rstrip("\n")
            if line not in counts.keys():
                counts[line] = 1
            else:
                counts[line] += 1
        
        keys_counts = []
        for key, count in counts.items():
            keys_counts.append((int(key), count))
        
        
        keys_counts = sorted(keys_counts, key=lambda x: x[1])
        
        sol = keys_counts[0][0] * keys_counts[1][0] * keys_counts[2][0]
        print(f'Solution: {sol}')


print('--------Part 1 Example---------')
solution1('input1.txt')

print('--------Part 1 Actual---------')
solution1('input2.txt')

print('--------Part 2 Example---------')
solution2('input1.txt')

print('--------Part 2 Actual---------')
solution2('input2.txt')