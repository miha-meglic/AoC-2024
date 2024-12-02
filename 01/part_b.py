from collections import Counter
import aocd

data = aocd.get_data(day=1, year=2024)

list_a = []
list_b = []
for line in data.splitlines():
    a, b = line.split()
    list_a.append(a)
    list_b.append(b)

ca = Counter(list_a)
cb = Counter(list_b)

result = sum(abs(int(a) * cb[a]) for a in ca)

aocd.submit(result, part="b", day=1, year=2024)
