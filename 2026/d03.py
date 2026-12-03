from itertools import combinations
from collections import defaultdict
from math import isclose


def parse_trees(s:str):
  trees = list()
  for y, row in enumerate(s.strip().splitlines()):
    for x, c in enumerate(row):
      if c == '#':
        trees.append((x, y))
  return trees

def subxy(p1, p2):
  dx = p1[0] - p2[0]
  dy = p1[1] - p2[1]
  return dx, dy

def manhattan_dist(p1, p2):
  dx, dy = subxy(p1, p2)
  return abs(dx) + abs(dy)

def is_same_axis(p1, p2, p3, p4):
  dx12, dy12 = subxy(p2, p1)
  dx34, dy34 = subxy(p4, p3)
  if isclose(dy12, 0) and isclose(dy34, 0): return True
  if isclose(dy12, 0) and not isclose(dy34, 0): return False
  if not isclose(dy12, 0) and isclose(dy34, 0): return False
  m12 = dx12 / dy12
  m34 = dx34 / dy34
  return isclose(m12, m34)

def part1(inp:str):
  trees = parse_trees(inp)
  edges = defaultdict(list)
  for t1, t2 in combinations(trees, 2):
    dx = t1[0] - t2[0]
    dy = t1[1] - t2[1]
    isx0 = dx==0
    isy0 = dy==0
    if (isx0 or isy0) and not (isx0 and isy0):
      edges[t1].append(t2)
      edges[t2].append(t1)

  squares = list()
  for t1 in trees:
    for t2 in edges[t1]:
      if t2 == t1: continue
      p12 = manhattan_dist(t1, t2)
      for t3 in edges[t2]:
        if t3 == t1: continue
        if t3 == t2: continue
        p23 = manhattan_dist(t2, t3)
        if p23 != p12: continue
        if is_same_axis(t1, t2, t1, t3): continue
        for t4 in edges[t3]:
          if t4 == t1: continue
          if t4 == t2: continue
          if t4 == t3: continue
          p34 = manhattan_dist(t3, t4)
          if p34 != p12: continue
          for tx in edges[t4]:
            if tx == t1:
              sq = set((t1,t2,t3,t4))
              if sq in squares: continue
              squares.append(sq)

  return len(squares)

# ===================================================================================

def get_adjacent_squares_from_edge(p1, p2):
  dx, dy = subxy(p2, p1)
  yield (p1, p2, (p2[0] + dy, p2[1] - dx), (p1[0] + dy, p1[1] - dx))
  yield (p1, p2, (p2[0] - dy, p2[1] + dx), (p1[0] - dy, p1[1] + dx))

def is_full_intersect(points, points_to_test):
  for p in points_to_test:
    if not p in points:
      return False
  return True  

def part2(inp:str):
  trees = set(parse_trees(inp))
  squares = list()
  for t1, t2 in combinations(trees, 2):
    for sq in map(set, get_adjacent_squares_from_edge(t1, t2)):
      if is_full_intersect(trees, sq) and not sq in squares:
        squares.append(sq)
  return len(squares)
