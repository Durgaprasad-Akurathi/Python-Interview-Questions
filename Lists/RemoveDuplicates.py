def RemoveDuplicates(lst):
    FinLst = []

    for i in lst:
        if i not in FinLst:
            FinLst.append(i)
    
    return FinLst

n = int(input('Enter the number of elements: '))
lst = []
for i in range(n):
    inp = int(input())
    lst.append(inp)

print('List after Removing the Duplicates: ', RemoveDuplicates(lst))