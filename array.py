import pandas as pd

marks=pd.Series([78,85,96,88,82])
print(marks)
print()
marks=pd.Series([78,85,96,88,82],index=['a','b','c','d','e'])
print(marks)
print(marks['c'])
print(marks.min())
print(marks.max())