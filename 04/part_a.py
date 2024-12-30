import aocd
import re

data = aocd.get_data(day=4, year=2024)
lines = data.splitlines()

def count_xmas(line: str) -> int:
	return len(re.findall("XMAS", line))

def count_xmas_lines(lines: list[str]) -> int:
	count = 0
	for line in lines:
		count += count_xmas(line)
		count += count_xmas(line[::-1])

	return count

def colonize_lines(lines: list[str]) -> list[str]:
	lines_cols = ["" for _ in range(len(lines[0]))]
	for i in range(len(lines[0])):
		for j in range(len(lines)):
			lines_cols[i] += lines[j][i]
	return lines_cols

def diagonalize_lines(lines: list[str], pozitive_diag: bool = True) -> list[str]:
	lines_diag = list()

	for i in range(-len(lines[0]) + 1, len(lines)):
		y = i
		x = 0 if pozitive_diag else len(lines[0]) - 1
		new_line = ""

		while 0 <= x < len(lines[0]) and y < len(lines):
			if y >= 0:
				new_line += lines[y][x]
			x += 1 if pozitive_diag else -1
			y += 1
		
		lines_diag.append(new_line)

	return lines_diag

count = 0
count += count_xmas_lines(lines)
count += count_xmas_lines(colonize_lines(lines))
count += count_xmas_lines(diagonalize_lines(lines))
count += count_xmas_lines(diagonalize_lines(lines, pozitive_diag=False))

print(count)

aocd.submit(count, part="a", day=4, year=2024)
