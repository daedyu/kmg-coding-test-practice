g = int(input())
p = int(input())

gates = [i for i in range(0, g + 1)]
result = 0

def find_gate(gate):
    if gates[gate] == gate:
        return gate
    gates[gate] = find_gate(gates[gate])
    return gates[gate]

for i in range(p):
    dock = int(input())
    tmp = find_gate(dock)
    if tmp == 0:
        break
    result += 1
    gates[tmp] = find_gate(tmp - 1)

print(result)