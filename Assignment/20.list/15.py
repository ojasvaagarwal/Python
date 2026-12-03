r, c = map(int, input("Enter the number of rows and columns: ").split())
mat1 = []
for i in range(r):
    row = list(map(int, input(f"Enter the mat1 row{i+1}: ").split()[:c]))
    mat1.append(row)

mat2 = []
for i in range(r):
    row = list(map(int, input(f"Enter the mat2 row{i+1}: ").split()[:c]))
    mat2.append(row)

result = []
for i in range(r):
    row = [mat1[i][j] + mat2[i][j] for j in range(c)]
    result.append(row)

for i in result:
    print(i)