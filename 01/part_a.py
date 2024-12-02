import aocd

data = aocd.get_data(day=1, year=2024)

list_a = []
list_b = []
for line in data.splitlines():
    a, b = line.split()
    list_a.append(a)
    list_b.append(b)

list_a.sort()
list_b.sort()

diffs = [abs(int(a) - int(b)) for a, b in zip(list_a, list_b)]
result = sum(diffs)

print(result)

aocd.submit(result, part="a", day=1, year=2024)
