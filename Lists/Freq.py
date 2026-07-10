def Freq(lst):
    cnt = {}
    for i in lst:
        cnt[i] = cnt.get(i, 0)+1

    return cnt

n = int(input('Enter the number of elements: '))
lst = []
for i in range(n):
    inp = int(input())
    lst.append(inp)

print('Frequency of the each element: ', Freq(lst))