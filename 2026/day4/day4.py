import pathlib

lines = pathlib.Path("data.txt").read_text().split("\n")
mystery_set = set("?")

def solve_line(line):
  for length in range(1, len(line)+1):
    candidates = []
    for offset in range(length):
      colors = set(line[i] for i in range(offset, len(line), length)) 
      candidates.append(colors)
    if all(len(candidate - mystery_set) <= 1 for candidate in candidates):
      return length

def part1():
  return sum(solve_line(line) for line in lines)

def part2():
  return solve_line("".join(lines))

print(part1(), part2())