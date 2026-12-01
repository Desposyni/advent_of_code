from collections import Counter

with open('d1p1.in') as f:
    IDs = f.read().split('\n')
    IDs = list(map(int, IDs))

c = Counter(IDs).most_common()[-3:]
print(c)

product = 1
for i, _ in c:
    product *= i

print(product)