# identify the three most common IDs in the list. Analyze your list of IDs.
# What do you get if you multiply together the three IDs which appear most often?
with open('d1p1.in') as f:
    raw = f.read().split('\n')
from collections import Counter
mostCommon = Counter(raw).most_common(3)
moremore = int(mostCommon[0][0]) * int(mostCommon[1][0]) * int(mostCommon[2][0])
print(moremore)