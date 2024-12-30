import aocd
import re

data = aocd.get_data(day=3, year=2024)

sum = 0
do = True
for m in re.finditer("((mul)\(([0-9]{1,3}),([0-9]{1,3})\))|(do\(\))|(don't\(\))", data):
	if m.group(5):
		do = True
	elif m.group(6):
		do = False
	elif do:
		sum += int(m.group(3)) * int(m.group(4))

print(sum)

aocd.submit(sum, part="b", day=3, year=2024)
