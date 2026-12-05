import pathlib
import itertools
import re
import sys

sys.setrecursionlimit(1_000_000)
data = pathlib.Path("data.txt").read_text()
buttons_regex = r"\[(\d)\]|\[\*(\d)\]|\[/(\d)\]|\[(\d\->\d)\]|\[(oct)\]|\[(bksp)\]"

def make_button_func(match):
  if match[0]: #[A]
    return lambda x: x * 10 + int(match[0])
  elif match[1]: #[*A]
    return lambda x: x * int(match[1])
  elif match[2]: #[/A]
    return lambda x: x // int(match[2])
  elif match[3]: #[A->B]
    substr, replacement = match[3].split("->")
    return lambda x: int(str(x).replace(substr, replacement))
  elif match[4]: #[oct]
    return lambda x: int(oct(x)[2:])
  elif match[5]: #[bksp]
    return lambda x: x // 10

def parse_buttons(buttons_str):
  return [make_button_func(match) for match in re.findall(buttons_regex, buttons_str)]

def solve_recurse(buttons, limit, results=set(), value=0, depth=0):
  results.add(value)
  if limit and depth+1 > limit:
    return
  for button in buttons:
    new_value = button(value)
    if new_value > 9999:
      continue
    if not limit and new_value in results:
      continue
    solve_recurse(buttons, limit, results, new_value, depth+1)
  return results

buttons = parse_buttons(data)

def part1():
  return sum(solve_recurse(buttons, 3, set()))

def part2():
  return sum(solve_recurse(buttons, False, set()))

print(part1(), part2())