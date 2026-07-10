def SecondLargestSmallest(lst):
    FinLst = sorted(lst)
    return FinLst[-2], FinLst[1]

n = int(input('Enter the number of elements: '))
lst = []
for i in range(n):
    inp = int(input())
    lst.append(inp)

print('Second Largest and Second Smallest is: ', SecondLargestSmallest(lst))