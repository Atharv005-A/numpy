import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt 

# Case Study 1: Problem Statement

# Using the Tips dataset:

# 1. Extract total bill and tip as NumPy arrays.(2 M)
# 2. Detect missing values in tip and total bill. (5 M)
# 3. Fill missing tip with the median.(5 M)
# 4. Rank customers by tip percentage.(5 M)
# 5. Scatter plot: total bill vs tip. (8 M)

#load the tips dataset 
tips=sns.load_dataset('tips')

#1
total_bill_np=tips['total_bill'].to_numpy()
tip_np=tips['tip'].to_numpy()

# print("NumPy Array - total_bill:\n",total_bill_np[:10])
# print("NumPy Array - tip :\n",tip_np[:10])


#2
missing_total_bill=tips['total_bill'].isna().sum()
misssing_tip=tips['tip'].isna().sum()

# print("\n Misssin total_bill values: ",missing_total_bill)
# print("\n missing tip values: ",misssing_tip)


#3
median_tip=tips['tip'].median()
tips['tip']=tips['tip'].fillna(median_tip)

# print("\n median tip : ",median_tip)
# print("missing tip values after filling ",tips['tip'].isna().sum())

#4 rank customer by tip percentage
tips['tip_percent']=(tips['tip']/tips['total_bill'])*100
tips['tip_rank']=tips['tip_percent'].rank(ascending=False)

# print("\n Top 5 customers by tip percentage")
# print(tips[['total_bill','tip','tip_percent','tip_rank']].head())


plt.figure(figsize=(8,6))
plt.scatter(tips['total_bill'],tips['tip'])
plt.xlabel('total bill ($)')
plt.ylabel('tip($)')
plt.title('sctter plot total bill vs tip')
plt.grid(True)
plt.show()
