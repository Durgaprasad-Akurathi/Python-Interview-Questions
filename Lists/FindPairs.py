def FindPairs(lst, target):
    pairs = []
    seen = set()
    
    for i in lst:
        complement = target - i
        if complement in seen:
            pairs.append((complement, i))
        seen.add(i)
        
    return pairs

n = int(input('Enter the number of elements: '))
lst = []
for i in range(n):
    inp = int(input())
    lst.append(inp)

target = int(input('Enter the target: '))

print('Pairs that sum up to target: ', FindPairs(lst, target))
