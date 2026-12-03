# Create a tuple containing five numbers and print it.

t = (1,2,3,4,5)
print(t)

# Create a tuple containing your name, age, and city. Print each value using indexing.

t=("Ojasva",18,"Surat")
print(t[0],t[1],t[2])

# Create a tuple of six fruits. Print the first, third, and last elements.

t=("apple","mango","banana","guava","pomogranete","dragon fruit")
print(t[0],t[2],t[-1])

# Create a tuple of numbers from 1 to 10. Print the elements from index 2 to index 6 using slicing.

t=(1,2,3,4,5,6,7,8,9,10)
print(t[2:7])

# Reverse a tuple using slicing.

print(t[::-1])

# Join two tuples using the + operator.

t1 = (1,2,3,4,5)
t2 = (6,7,8,9,10)
t = t1+t2
print(t)

# Repeat a tuple three times using the * operator.

print(t*3)

# Check whether the number 50 exists in a given tuple.

print(50 in t)

# Count how many times the number 10 appears in a tuple.

print(t.count(10))

# Find the smallest, largest, and total of all numbers in a tuple.

print(min(t),max(t),sum(t))

# Use a for loop to print every element of a tuple.

print(" ".join([str(i) for i in t]))

# Create a tuple with one element and check its data type.

t1 = (1)
t2 = (1,)
print(type(t1),type(t2))

# Try to change an element in a tuple. Observe the error and explain why it occurs.

t1 = (1,2,3,4)
# t1[0] = 23  # TypeError: 'tuple' object does not support item assignment
# it occurs due to imutability of tuple

# Unpack a tuple containing a person's name, age, and marks into three variables.

name, age, marks = ("Ojasva",18,100)
print(name, age, marks)

# Swap two variables using tuple unpacking.

a,b = "a","b"
a,b = (b,a)
print(a,b)