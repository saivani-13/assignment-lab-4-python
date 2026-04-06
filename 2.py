def get_range(*nums):
    maximum = nums[0]
    minimum = nums[0]

    for n in nums:
        if n > maximum:
            maximum = n
        if n < minimum:
            minimum = n

    return maximum - minimum


print(get_range(1.0, 2.9, 3.0, 4.5, 5.0))