def MergedTwoLists(lst1, lst2):
    FinalLst = []
    i = j =  0
    while i<len(lst1) and j<len(lst2):
        if lst1[i] < lst2[j]:
            FinalLst.append(lst1[i])
            i += 1
        else: 
            FinalLst.append(lst2[j])
            j += 1

    FinalLst.extend(lst1[i:])
    FinalLst.extend(lst2[j:])

    return FinalLst

lst1 = [1, 2, 3, 4, 5]
lst2 = [-4, -3, -2, -1, 0]

print("Final List after merging two lists: ", MergedTwoLists(lst1, lst2))