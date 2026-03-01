# MISD - Same Data, Different Instructions
matrix = [[1, 2], [3, 4]]

def algorithm_add(m):
    return [[x + 1 for x in row] for row in m]

def algorithm_multiply(m):
    return [[x * 2 for x in row] for row in m]

result1 = algorithm_add(matrix)
result2 = algorithm_multiply(matrix)

print("MISD Result (Add):", result1)
print("MISD Result (Multiply):", result2)