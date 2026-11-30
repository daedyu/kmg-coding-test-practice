n = input()

stack = []
pairs = []

for i, c in enumerate(n):
    if c == ')':
        i2, c2 = stack.pop()
        while c2 != '(':
            i2, c2 = stack.pop()
        pairs.append((i2, i))
    else:
        stack.append((i, c))

result = set()

for mask in range(1, 1 << len(pairs)):
    sets = set()
    for i in range(len(pairs)):
        if mask & (1 << i):
            sets.update(pairs[i])
    n2 = ''
    for i, c in enumerate(n):
        if i not in sets:
          n2 += c
    result.add(n2)

print(*sorted(result), sep='\n')