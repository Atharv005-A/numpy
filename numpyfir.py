import numpy as np

# create 1 dimensional array using numpy
# marks = np.array([10,25,56,78,32])
# print(marks)

# create two dimensional array
# marks = np.array([
#     [15,43,44,75,72],
#     [45,35,86,98,12],
#     [56,89,57,63,72],
#     [78,85,96,88,82]
# ])
# print(marks)
# print(marks.ndim)
# print(marks.shape)
# print(marks.size)
# print(marks.dtype)
# print(marks[0])
# print(marks[:,1])
# print(marks[1,2])
# print(marks[0:2,:])

# Array functions
# print(np.zeros((3,3)))
# print(np.ones((2,3)))
# print(np.arange(1,11))
# print(np.linspace(0,100,5))

# Mathematical operations
# print(marks + 5)
# print(marks * 2)
# print(marks - 10)
# print(marks / 2)

# Aggregation functions
# print(marks.sum())
# print(marks.mean())
# print(marks.min())
# print(marks.max())

# Axis operations
# print(marks.mean(axis = 0)) #columns wise approach
# print(marks.mean(axis = 1)) #row wise approach

students = np.array(["Sneha", "Minakshi", "Darshana", "Dev", "Harshit"])
marks = np.array([
    [15,43,44,75,72],
    [45,35,86,98,12],
    [56,89,57,63,72],
    [78,85,96,88,82],
    [67,87,88,90,54]
])

print(marks)

stude_avg = marks.mean(axis=0)
print("average marks of students : ",stude_avg)

failed = (marks < 40).sum(axis=1)
print("Failed students : ",failed)

sup = students[stude_avg < 50]
print("students need support :",sup)

max = marks.max(axis=0)
print("highest marks : ",max)

min = marks.min(axis=0)
print("highest marks : ",min)