def KRotations(lst, k):
    k = k%len(lst)

    while k > 0:
        temp = lst[0]
        for i in range(len(lst)-1):
            lst[i] = lst[i+1]
        lst[-1] = temp
        k -= 1

    return lst

n = int(input('Enter the number of elements: '))
lst = []
for i in range(n):
    inp = int(input())
    lst.append(inp)

k = int(input('Enter the k value: '))

print('Frequency of the each element: ', KRotations(lst, k))