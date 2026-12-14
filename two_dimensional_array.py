import numpy as np
import pandas as pd

marks = np.array([
    [15,43,44,75,72],
    [45,35,86,98,12],
    [56,89,57,63,72],
    [78,85,96,88,82]
])

# print(marks)

data = {
    "Python" : [15,43,44,75,72],
    "DSA" : [45,35,86,98,12],
    "DBMS" : [56,89,57,63,72],
    "NT" : [78,85,96,88,82]
}
# print(data)

df = pd.DataFrame(data)
print(df)

marks1 = pd.Series([45,35,86,98,12],
                   index = ["Prithvi","Vaibhav","Atharv","Shruti","Abhilasha"])
print(marks1)
print(marks1["Prithvi"])
print(marks1.mean())
print(marks1.max())
print(marks1.min())
print(marks1.sum())

print(df.shape)
print(df.columns)
print(df.size)
print(df.dtypes)

#selecting rows and column 
#selecting one row
print(df.loc[3])
print(df.loc[1:3])
print(df.loc[1:2])
print(df.loc[0,"Python"])