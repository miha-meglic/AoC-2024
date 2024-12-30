import aocd
import re

data = aocd.get_data(day=3, year=2024)

sum = 0
do = True
for m in re.finditer("mul\(([0-9]{1,3}),([0-9]{1,3})\)", data):
	sum += int(m.group(1)) * int(m.group(2))

print(sum)

aocd.submit(sum, part="a", day=3, year=2024)
