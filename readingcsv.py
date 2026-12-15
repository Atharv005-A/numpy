import pandas as pd

df=pd.read_csv("sales.csv")#reading csv file
# print(df)
# print(df.head())#returns first five records
# print(df.tail())#returns last five records
# print(df.shape)#returns number of rows and columns
# print(df.info())#returns column datatypes and not-null values ,basically information

# print(df.describe())# returns statstical summary such as count.mean,min,max,std diviation etc
# print(df["Category"].unique())#returns unique values
# print(df["Category"].value_counts())#returns the count of occurance of unique category


