def ReverseList(lst):
    left, right = 0, len(lst)-1
    while right > left:
        lst[left], lst[right] = lst[right], lst[left]
        left += 1
        right -= 1

    return lst


n = int(input('Enter the number of elements: '))
lst = []
for i in range(n):
    inp = int(input())
    lst.append(inp)

print('Printing is the list in reverse: ', ReverseList(lst))