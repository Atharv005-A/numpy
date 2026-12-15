import pandas as pd
#combining datasets -concat and merge

#concating dataframes
group1=pd.DataFrame({
    "Name":["Swara","Bharat"],
    "Marks":[85,78]
})

group2=pd.DataFrame({
    "Name":["Charu","Dev"],
    "Marks":[65,95]
})

combined=pd.concat(
    [group1,group2],
    ignore_index=True
)
# print(combined)


student=pd.DataFrame({
    "Rno":[101,102,103],
    "Name":["Ashish","Charu","Dev"]
})

marks=pd.DataFrame({
    "Rno":[101,102,103],
    "Python":[78,65,85],
    "DSA":[84,88,95],
    "ADBMS":[94,81,59],
    "NT":[74,65,99]
})

result=pd.merge(
    student,
    marks,
    on="Rno"
)
# print(result)


