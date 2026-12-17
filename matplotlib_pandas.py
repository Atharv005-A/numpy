########### MATPLOTLIB AND PANDAS ############################
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
#read sales 
df=pd.read_csv("sales.csv")
# print(df.head())


#create revenue column
df["Revenue"]=df["Quantity"]*df["Price"]
# print(df)

cat_revenue=df.groupby("Category")["Revenue"].sum()
# print(cat_revenue)

#visulization
# cat_revenue.plot(
#     kind="bar",
#     color="skyblue",
#     edgecolor="black"
# )
# plt.title("Category wise revenue")
# plt.xlabel("Category")
# plt.ylabel("Revenue")
# plt.xticks(rotation=45)
# plt.show()



### Pie chart -category wise quantity sold
# cat_qty=df.groupby("Category")["Quantity"].sum()
# plt.pie(
#     cat_qty,
#     labels=cat_qty.index,
#     autopct="%1.11f%%",
#     startangle=90
# )
# plt.title("Category wise quantity sold")
# plt.show()




### Histogram - product prize distribution

# plt.hist(
#     df["Price"],
#     bins=6,
#     color="purple",
#     edgecolor="green"
# )

# plt.title("distribution of product prize")
# plt.xlabel("Product prize")
# plt.ylabel(" No of Prodcuts")
# plt.show()




### Scatter plot --- Qunatity VS Revenue

# plt.scatter(
#     df["Quantity"],
#     df["Revenue"],
#     color="purple",
#     s=80
# )

# plt.title("Qunatity VS Revenue")
# plt.xlabel("Quantity")
# plt.ylabel("Revenue")
# plt.grid(True)
# plt.show()



## line plot -- Revenue by order

plt.plot(
    df["OrderID"],
    df["Revenue"],
    color="purple",
    marker="*"
)
plt.title("Revenue across orders")
plt.xlabel("ORderID")
plt.ylabel("Revenue")
plt.show()