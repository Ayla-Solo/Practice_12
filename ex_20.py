def comp(a, b, m, n):
    #  если одна из строк пуста
    if m == 0 or n == 0:
        return 0

    # Если последние символы совпадают
    if a[m - 1] == b[n - 1]:
        return 1 + comp(a, b, m - 1, n - 1)

    # Иначе берём максимум из двух вариантов
    return max(comp(a, b, m - 1, n), comp(a, b, m, n - 1))



a = "1234"
b = "5612378"
print(comp(a, b, len(a), len(b)))