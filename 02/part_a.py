import aocd

data = aocd.get_data(day=2, year=2024)

def check_levels(levels: list[str]) -> bool:
	incrementing = True if int(levels[0]) < int(levels[1]) else False
	
	for i in range(len(levels) - 1):
		diff = int(levels[i]) - int(levels[i+1])
		if incrementing and -1 >= diff >= -3 or not incrementing and 1 <= diff <= 3:
			continue
		else:
			return False
		
	return True

count = 0
for report in data.splitlines():
	if check_levels(report.split(" ")):
		count += 1

print(count)

aocd.submit(count, part="a", day=2, year=2024)
