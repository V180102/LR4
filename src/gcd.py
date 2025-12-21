def gcd(a, b):
    if not (isinstance(a, int) and isinstance(b, int)):
        raise TypeError("Only integers allowed")
    a, b = abs(a), abs(b)
    if a == 0 and b == 0:
        return 0
    while b != 0:
        a, b = b, a % b
    return a
