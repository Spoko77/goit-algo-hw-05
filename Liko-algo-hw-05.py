"""
Завдання
Порівняйте ефективність алгоритмів пошуку підрядка:
Боєра-Мура, Кнута-Морріса-Пратта та Рабіна-Карпа
на двох текстових файлах через timeit.
"""

import timeit


def boyer_moore(text, pattern):
    n = len(text)
    m = len(pattern)
    if m == 0:
        return 0

    bad_char = {}
    for i in range(m):
        bad_char[pattern[i]] = i

    s = 0
    while s <= n - m:
        j = m - 1
        while j >= 0 and pattern[j] == text[s + j]:
            j -= 1
        if j < 0:
            return s
        else:
            shift = j - bad_char.get(text[s + j], -1)
            s += max(1, shift)
    return -1


def kmp(text, pattern):
    n = len(text)
    m = len(pattern)
    if m == 0:
        return 0

    lps = [0] * m
    length = 0
    i = 1
    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    i = j = 0
    while i < n:
        if pattern[j] == text[i]:
            i += 1
            j += 1
            if j == m:
                return i - j
        else:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1
    return -1


def rabin_karp(text, pattern):
    n = len(text)
    m = len(pattern)
    if m == 0:
        return 0
    if m > n:
        return -1

    base = 256
    prime = 101

    h = pow(base, m - 1, prime)
    p_hash = 0
    t_hash = 0

    for i in range(m):
        p_hash = (base * p_hash + ord(pattern[i])) % prime
        t_hash = (base * t_hash + ord(text[i])) % prime

    for i in range(n - m + 1):
        if p_hash == t_hash:
            if text[i:i + m] == pattern:
                return i
        if i < n - m:
            t_hash = (base * (t_hash - ord(text[i]) * h) + ord(text[i + m])) % prime
            if t_hash < 0:
                t_hash += prime
    return -1


def measure(algo, text, pattern, repeats=5):
    timer = timeit.Timer(lambda: algo(text, pattern))
    return min(timer.repeat(repeat=repeats, number=1))


def main():
    with open("/Users/ivan.liko/Downloads/стаття 1.txt", encoding="cp1251") as f:
        text1 = f.read()
    with open("/Users/ivan.liko/Downloads/стаття 2.txt", encoding="cp1251") as f:
        text2 = f.read()

    real1 = "алгоритм"
    real2 = "структури даних"
    fake = "квантова телепортація"

    print(f"{'Випадок':<24} | {'Боєра-Мура':>12} | {'КМП':>12} | {'Рабіна-Карпа':>14}")
    print("-" * 72)

    # Стаття 1, реальний підрядок
    bm = measure(boyer_moore, text1, real1)
    km = measure(kmp, text1, real1)
    rk = measure(rabin_karp, text1, real1)
    print(f"{'Стаття 1, реальний':<24} | {bm:>12.6f} | {km:>12.6f} | {rk:>14.6f}")

    # Стаття 1, вигаданий підрядок
    bm = measure(boyer_moore, text1, fake)
    km = measure(kmp, text1, fake)
    rk = measure(rabin_karp, text1, fake)
    print(f"{'Стаття 1, вигаданий':<24} | {bm:>12.6f} | {km:>12.6f} | {rk:>14.6f}")

    # Стаття 2, реальний підрядок
    bm = measure(boyer_moore, text2, real2)
    km = measure(kmp, text2, real2)
    rk = measure(rabin_karp, text2, real2)
    print(f"{'Стаття 2, реальний':<24} | {bm:>12.6f} | {km:>12.6f} | {rk:>14.6f}")

    # Стаття 2, вигаданий підрядок
    bm = measure(boyer_moore, text2, fake)
    km = measure(kmp, text2, fake)
    rk = measure(rabin_karp, text2, fake)
    print(f"{'Стаття 2, вигаданий':<24} | {bm:>12.6f} | {km:>12.6f} | {rk:>14.6f}")

    print("\nДетальні висновки наведено у файлі readme-hw-05.md")


if __name__ == "__main__":
    main()
