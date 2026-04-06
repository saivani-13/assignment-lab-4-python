def insert_in_sorted(num, lst):
    for i in range(len(lst)):
        if num < lst[i]:
            lst.insert(i, num)
            return lst
    lst.append(num)
    return lst


print(insert_in_sorted(4, [1, 3, 9]))
print(insert_in_sorted(10, [1, 3, 9]))