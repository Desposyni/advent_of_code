from builtins import str
from dataclasses import dataclass
from re import search

@dataclass
class Wire:
    """A wire holds one signal and connects to one or more wires."""
    name: str
    signal: int
    connects: list

with open('d1p1.in') as f:
    lines = f.read().split('\n')

print(lines)

wires = {}
for line in lines:
    #wires[search(r'([a-z])+$', line).group()] =
    wires[line.split(" -> ")[1]] =  (line.split(" -> ")[0]).split()
print(wires)

print(wires['bo'][1])
