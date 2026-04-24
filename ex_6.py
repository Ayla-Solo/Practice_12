def degree5(n):
    if n == 1:
        return 0
    if n % 5 != 0:
        return -1
    next_n = n // 5
    res = degree5(next_n)
    if res == -1:
        return -1
    return res + 1