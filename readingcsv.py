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

#sorting and filtering
# exp=df[df["Price"]>100]
# print(exp)#retuns expensive product details

#filtering by multiple condions
# result=df[
#     (df["Category"]=="Electronics")&
#     (df["Price"]>50)
#     ]
# print(result)#retuns data which has category elctronic and price greter than 50


# sorted_price=df.sort_values(
#     by="Price",
#     ascending=False
# )
# print(sorted_price)#returns sorted list in descending order of price


#sorting based on multiple colums
# sorted_col=df.sort_values(
#     by=["Category","Price"],
#     ascending=[True,False]
# )
# print(sorted_col)



### handling missing values and duplicate data
data={
    "Name":["Rohan","Harshita","Chitra","Rohan","Ameya","Chitra"],
    "marks":[85,None,74,None,91,74],
    "Attendance":[72,56,None,85,72,None]
}
df=pd.DataFrame(data)
# print(df)
# print(df.isnull())#identifies missing values
# print(df.isnull().sum())#count the muissing values column by column
# clean_df=df.dropna()
# print(clean_df)#removes record containg missing values

# df["marks"]=df["marks"].fillna(df["marks"].mean())
# df["Attendance"]=df["Attendance"].fillna(df["Attendance"].mean())
# print(df)#fills none values with mean values

# df=df.drop_duplicates#removes duplicate values
# print(df)