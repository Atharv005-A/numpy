import numpy as np
import matplotlib.pyplot as plt

students=np.array(["Charu","Bharat","Swara","Ashish","Rohan"])

marks=np.array([
    [78,85,94,82],
    [89,35,96,79],
    [63,65,28,69],
    [56,38,71,63],
    [86,69,76,89]
])

subjects=["Python","DSA","ADBMS","NT"]
# print(marks)
# print(subjects)

#calculate subject wise avg
sub_avg=marks.mean(axis=0)

#calculate student wise avg
std_avg=marks.mean(axis=1)


# print("subject wise average is :",sub_avg)
# print("student wise average is : ",std_avg)



###1.Line graph- subject wise average
# plt.plot(
#     subjects,
#     sub_avg,
#     color="black",
#     marker="^",
#     linestyle="-",
#     linewidth=2,
#     markersize=8
# )
# plt.title("Subject wise average")
# plt.xlabel("Subjects")
# plt.ylabel("Average marks")
# plt.ylim(0,100)
# plt.grid(True)
# plt.show()




### 2. Bar chart- Student wise average

# plt.bar(
#     students,
#     std_avg,
#     color=["orange","grey","green","blue","purple"]
# )
# plt.title("student wise average")
# plt.xlabel("students")
# plt.ylabel("Average marks")
# plt.ylim(0,100)
# plt.grid(axis="y")
# plt.show()





#multiple line plot

# plt.plot(subjects,
#          marks[0],
#          marker="o",
#          label="Charu")


# plt.plot(subjects,
#          marks[1],
#          marker="s",
#          label="Bharat")


# plt.plot(subjects,
#          marks[2],
#          marker="^",
#          label="Swara")


# plt.plot(subjects,
#          marks[3],
#          marker="d",
#          label="Ashish")


# plt.plot(subjects,
#          marks[4],
#          marker="*",
#          label="Rohan")


# plt.title("subject wise students performance")
# plt.xlabel("subjects")
# plt.ylabel("marks")

# plt.legend()
# plt.grid(True)

# plt.ylim(0,100)
# plt.show()



##sctter plot
# plt.scatter(
#     sub_avg,
#     sub_avg[:4],
#     color="orange",
#     s=100
# )

# plt.title("sctter plot demo")
# plt.xlabel("subjects avg")
# plt.ylabel("student avg")
# plt.grid(True)
# plt.show()



#sctter 2
# study_hrs=np.array([1,2,3,4,5,6,7])
# stud_marks=np.array([40,78,56,85,60,96,74])
# plt.scatter(
#     study_hrs,
#     stud_marks,
#     color="green"
# )
# plt.title("study hrs vs marks")
# plt.xlabel("study hrs")
# plt.ylabel("marks")
# plt.grid(True)
# plt.show()



############## HISTOGRAM #################
all_marks=marks.flatten()
plt.hist(
    all_marks,
    bins=5,
    color="skyblue",
    edgecolor="black"
)
plt.title("distribution of student marks")
plt.xlabel("marks")
plt.ylabel("frequncy")
plt.show()