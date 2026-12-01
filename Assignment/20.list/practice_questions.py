# Create a list of five numbers and print the first and last elements.

l = [1,2,3,4,5]
print(l[0],l[-1])

# Create a list of five names. Update the second name.

l = ["py","cpp","c","js","json"]
l[1]="c#"
print(l)

# Traverse a list of numbers using a for loop and print each number.

l = [1,2,3,4,5,6,7,8,9,10]
for i in l:
    print(i,end=" ")
print()

# Add an element using append(), insert(), and extend(). Observe the difference.

l = [1,2,3,4,5,6,7,8,9,0]
l.append(11)
l.insert(-3,"A")
l.extend(["g","h"])
print(l)

# Remove an element using remove() and pop().

l=[1,2,3,4,5,6,7,8,9]
print(l.remove(5) or l.pop(-2))
print(l)

# Check whether a given value exists in a list using in.

print(6 in l)
print(5 in l)

# Find the length of a list without manually counting its elements.

print(sum([1 for i in l]))

# Given a list of ten numbers, print the first five elements using slicing.

l = [1,2,3,4,5,6,7,8,9,0]
print(l[:5])

# Given a list, print every second element using slicing.

l = [1,2,3,4,5,6,7,8,9,0]
print(l[1::2])

# Reverse a list using slicing without changing the original list.

print(l[::-1])

# Create a nested list containing three rows of three numbers. Print the middle element.

l = [[1,2,3],[4,5,6],[7,8,9]]
print(l[1][1])

# Traverse a 2D list using nested loops and print it in row-and-column format.

for i in l:
    for j in i:
        print(j,end=" ")
    print()

# Create a 2 × 2 matrix and calculate the sum of all its elements.

mat = [[1,2],[3,4]]
c=0
for i in mat:
    for j in i:
        c+=j
print(c)

# Create two 2 × 2 matrices and add them using nested loops.

mat1 = [[1,2],[3,4]]
mat2 = [[5,6],[7,8]]
mat0 = [[0,0],[0,0]]

for i in range(len(mat0)):
    for j in range(len(mat[i])):
        mat0[i][j] = mat1[i][j] + mat2[i][j]
print(mat0)