import numpy as np
#colmn:patient 1,patient 2 and patient 3
#row:three illustrative timing reding of heart rate

heart_rate=np.array([
    [12,80,85],
    [76,72,84],
    [82,85,90]
])


#avg heart rate of patient
print(heart_rate.mean(axis=0))

#highest heart rate for each patient
print(heart_rate.max(axis=0))

#find heart rate above 80
print(heart_rate>80)