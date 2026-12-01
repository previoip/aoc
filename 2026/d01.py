from collections import defaultdict 
from itertools import starmap

def parse(s: str):
  yield from s.splitlines()

def countunique(iterable):  
  counter = defaultdict(int)
  for i in parse(iterable):
    counter[i] += 1
  return counter

def part1(inp: str):
  cids = countunique(parse(inp))
  sids = sorted(cids, key=cids.get)[-3:]
  sids = list(map(int, sids))
  return sids[0] * sids[1] * sids[2]

def part2(inp: str):
  cids = countunique(parse(inp))
  sids = sorted(cids.keys(), key=cids.get)[:3]
  sids = list(map(int, sids))
  return sids[0] * sids[1] * sids[2]
