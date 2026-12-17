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
print(cat_revenue)

#visulization
cat_revenue.plot(
    kind="bar",
    color="skyblue",
    edgecolor="black"
)
plt.title("Category wise revenue")
plt.xlabel("Category")
plt.ylabel("Revenue")
plt.xticks(rotation=45)
plt.show()

