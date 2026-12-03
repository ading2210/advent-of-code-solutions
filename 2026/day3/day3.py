import pathlib

world = pathlib.Path("data.txt").read_text().split("\n")

def find_trees():
  trees = []
  for y, row in enumerate(world):
    for x, char in enumerate(row):
      if char == "#":
        trees.append((y, x))
  return trees

def check_corners(corners):
  for y, x in corners:
    if y < 0 or x < 0:
      return False
    if y >= len(world) or x >= len(world[0]):
      return False
    if world[y][x] != "#":
      return False
  return True

trees = find_trees()
squares = 0
all_squares = 0
for y, x in trees:
  for offset in range(1, min(len(world)-y, len(world[0])-x)):
    for skew in range(-min(offset, y), min(offset, x)):
      corners = ((y, x), (y+offset, x-skew), (y+offset+skew, x+offset-skew), (y+skew, x+offset))
      all_squares += check_corners(corners)
      if skew == 0:
        squares += check_corners(corners)

print(squares, all_squares)