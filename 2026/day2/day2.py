import pathlib
import collections

program = list(pathlib.Path("data.txt").read_text())
pattern = "roygbv"
world = pattern * (len(program) * 2)

def part1():
  index = 0
  for char in program:
    index = world.index(char, index + 1)
  return index

def part2():
  instructions = dict(collections.Counter(program))
  index = 0
  for i in range(len(program)):
    candidates = instructions.keys()
    best = (None, 0)
    for char in candidates:
      new_index = world.index(char, index + 1)
      if new_index > best[1]:
        best = (char, new_index)
    
    char, index = best
    instructions[char] -= 1
    if instructions[char] == 0:
      del instructions[char]

  return index

print(part1(), part2())