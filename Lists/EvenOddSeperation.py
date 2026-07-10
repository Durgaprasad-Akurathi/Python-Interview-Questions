def EvenOddSeperation(lst):
    EvenLst= []
    OddLst = [] 
    for i in lst:
        if i%2 == 0:
            EvenLst.append(i)
        else:
            OddLst.append(i)

    return EvenLst, OddLst

n = int(input('Enter the number of elements: '))
lst = []
for i in range(n):
    inp = int(input())
    lst.append(inp)

print('Even and Odd Elements in the list: ', EvenOddSeperation(lst))