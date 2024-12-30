import aocd

data = aocd.get_data(day=2, year=2024)

def check_levels(levels: list[str], dampener: bool = True) -> bool:
	incrementing = True if int(levels[0]) < int(levels[1]) else False
	
	for i in range(len(levels) - 1):
		diff = int(levels[i]) - int(levels[i+1])
		if incrementing and -1 >= diff >= -3 or not incrementing and 1 <= diff <= 3:
			continue
		elif dampener:
			return check_levels(levels[:i-1] + levels[i:], dampener=False) | check_levels(levels[:i] + levels[i+1:], dampener=False) | check_levels(levels[:i+1] + levels[i+2:], dampener=False)
		else:
			return False
		
	return True

count = 0
for report in data.splitlines():
	if check_levels(report.split(" ")):
		count += 1

print(count)

aocd.submit(count, part="b", day=2, year=2024)
