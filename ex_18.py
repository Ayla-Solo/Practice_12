def simmetr(s, i, j):
    #  если индексы сошлись или перешли друг за друга
    if i >= j:
        return True
    # Если символы не равны не палиндром
    if s[i] != s[j]:
        return False
    return simmetr(s, i + 1, j - 1)

print(simmetr("abcaba", 0, 5))
