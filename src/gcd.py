def gcd(a, b):
    if not all(isinstance(x, int) for x in (a, b)):
        raise TypeError("Only integers allowed")
    a, b = abs(a), abs(b)
    if a == 0 and b == 0:
        return 0
    while b:
        a, b = b, a % b
    return a
