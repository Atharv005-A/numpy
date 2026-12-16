import pandas as pd
##-----------------------Date and Time ---------------##
sensor_data = pd.DataFrame({
    "Date" : [
        "2026-12-01 09:00",
        "2026-12-01 10:00",
        "2026-12-01 11:00",
        "2026-12-01 12:00",
        "2026-12-02 09:00"
    ],
    "Temperature" : [25,30,31,29,31],
    "Humidity" : [65,60,58,63,61]
})

sensor_data["Date"] = pd.to_datetime(sensor_data["Date"])
# print(sensor_data)


#extract date componets
sensor_data["Day"]=sensor_data["Date"].dt.day
sensor_data["Hour"]=sensor_data["Date"].dt.hour
sensor_data["Month"]=sensor_data["Date"].dt.month
sensor_data["Year"]=sensor_data["Date"].dt.year
# print(sensor_data)


#daily average temp
sensor_data["Dateonly"]=sensor_data["Date"].dt.date
daily_avg=sensor_data.groupby(
    "Dateonly"
)["Temperature"].mean()
print(daily_avg)

#histogram
import matplotlib.pyplot as plt
# sensor_data["Temperature"].plot(
#     kind="hist",
#     title="temp distribution",
#     bins=5
# )
# plt.show()


#line
sensor_data["Temperature"].plot(
    kind="line",
    title="temp distribution"
)
plt.show()