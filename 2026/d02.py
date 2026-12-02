pmap = {
  'o': 'ygbvro',
  'y': 'gbvroy',
  'g': 'bvroyg',
  'b': 'vroygb',
  'v': 'roygbv',
  'r': 'oygbvr',
}

def eval(program):
  p = pmap['r']
  i = 0
  for c in program:
    i += p.index(c) + 1
    p = pmap[c]
  return i

def part1(prog:str):
  prog = prog.strip()
  return eval(prog)

def part2(prog:str):
  prog = prog.strip()
  order = list(pmap.keys())
  keycb = order.index
  prog = list(sorted(prog, key=keycb, reverse=True))
  return eval(prog)