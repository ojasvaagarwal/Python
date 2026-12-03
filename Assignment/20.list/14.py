r, c = map(int, input("Enter rows and columns: ").split())
mat = []
for i in range(r):
    row = list(map(int, input("Enter a row of values: ").split()[:c]))
    mat.append(row)

for row in mat:
    print(sum(row))