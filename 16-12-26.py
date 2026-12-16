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
# data={
#     "Name":["Rohan","Harshita","Chitra","Rohan","Ameya","Chitra"],
#     "marks":[85,None,74,None,91,74],
#     "Attendance":[72,56,None,85,72,None]
# }
# df=pd.DataFrame(data)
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




#calculate revenue
df["revenue"]=df["Quantity"]*df["Price"]
# print(df)

#create category based on price
# df["Price_Category"]=df["Price"].apply(
#     lambda x:"Premium" if x>=100
#     else "Medium" if x>=30
#     else "Budget"
# )
# print(df[["Product","Price","Price_Category"]])



#calculate discount and discount price
#10% discount on all price
# df["Discount"]=df["Price"]*0.10
# df["Disc_Price"]=df["Price"]-df["Discount"]
# print(df[[
#     "Product",
#     "Price",
#     "Discount",
#     "Disc_Price"
# ]])




#apply category specific discount
#elc 10,furniture 15,station 8
disc_rates={
    "Electronics":0.10,
    "Furniture":0.15,
    "Office Supplies":0.15,
    "Stationery":0.08
}
# df["Discount_Rate"]=df["Category"].map(disc_rates)
# df["Final_Price"]=(df["Price"]*(1-df["Discount_Rate"]))
# print(df[[
#     "Product",
#     "Category",
#     "Price",
#     "Discount_Rate",
#     "Final_Price"
# ]])




####Grouping and  aggregation ########

#calculate category wise revenue
category_sales=df.groupby("Category")["revenue"].sum()
# print(category_sales)

#toatal quantity sold category wise
category_qty=df.groupby("Category")["Quantity"].sum()
# print(category_qty)


#calculate multiple aggregate values
category_report=df.groupby("Category").agg(
    Total_ord=("OrderID","count"),
    Total_qty=("Quantity","sum"),
    Total_rev=("revenue","sum"),
    Avg_Unit_price=("Price","mean")
)
# print(category_report.round(2))



#overall summary
# print("Total Revenue: ",df["revenue"].sum())
# print("Total quantity sold: ",df["Quantity"].sum())
# print("Average revenue per order: ",df["revenue"].mean())
# print("highest order revenue: ",df["revenue"].max())
# print("Lowest order revenue: ",df["revenue"].min())
# print("Total orders: ",df["OrderID"].count())

from matplotlib import *

df.groupby("Product")["revenue"].sum().plot(
    kind="bar",
    title="product wise revenue"
)
plt.show()