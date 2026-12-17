# Case Study 2: Problem Statement Using the car_crashes dataset: 1. Create a NumPy array of total crashes from the dataset. (2 M) 2. Create a Series for alcohol-related crashes (alcohol). (5 M) 3. Check for missing values and fill missing entries in not_distracted using the column mean. (5 M) 4. Select all rows where speeding rate is greater than median. (5 M) 5. Plot a scatter plot of alcohol vs speeding. (8 M)   

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

car_crashes = sns.load_dataset("car_crashes")

#1. Create a NumPy array of total crashes from the dataset. (2 M) 
total_crashes = np.array(car_crashes["total"])
print("Total crashes:", total_crashes)

#2. Create a Series for alcohol-related crashes (alcohol). (5 M)
alcohol_crashes = pd.Series(car_crashes["alcohol"])
print("Alcohol-related crashes:")
print(alcohol_crashes)

#3. Check for missing values and fill missing entries in not_distracted using the column mean.
print("Missing values before filling:")
print(car_crashes.isna().sum())
not_distracted_mean = car_crashes["not_distracted"].mean()
car_crashes["not_distracted"] = car_crashes["not_distracted"].fillna(
    not_distracted_mean
)


#4. Select all rows where speeding rate is greater than median. (5 M) 
speeding_median = car_crashes["speeding"].median()
above_median_speeding = car_crashes[car_crashes["speeding"] > speeding_median]
print("Rows with speeding above the median:")
print(above_median_speeding)


#5. Plot a scatter plot of alcohol vs speeding. (8 M)
plt.scatter(car_crashes["alcohol"], car_crashes["speeding"])
plt.xlabel("Alcohol-related crashes")
plt.ylabel("Speeding-related crashes")
plt.title("Alcohol-related vs. Speeding-related Crashes")
plt.show()