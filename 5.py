def perfect_square(lst):
    result = []
    for n in lst:
        if int(n ** 0.5) ** 2 == n:
            result.append(n)
    return result


print(perfect_square([1, 25, 39, 36, 45, 74]))