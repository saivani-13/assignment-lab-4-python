def reduce_fraction(num, den):
    def gcd(a, b):
        while b:
            a, b = b, a % b
        return a

    g = gcd(num, den)
    return (num // g, den // g)


print(reduce_fraction(10, 50))
print(reduce_fraction(1, 2))