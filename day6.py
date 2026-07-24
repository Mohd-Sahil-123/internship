import pandas as pd
# df = pd.read_csv("null.csv")
# print(df)
# print("--------------------------------Filtering Data------------------------------------------")
# print(df[(df["Salary"]>40000) & (df["Department"]=="HR")])
# print("--------------------------Sorting Data------------------------------------------------")
# print(df.sort_values("Salary",ascending=False))
# print("--------------------------Renaming Data------------------------------------------------")
# print(df.rename(columns={"Employee_ID":"ID"}))
# print(df.describe())

# df = pd.read_csv("employee_data_20_rows.csv")
# print(df)
# print("--------------------------------------------------------------------------")
# print(df.head(3))
# print("--------------------------------------------------------------------------")
# print(df.tail(3))
# print("--------------------------------------------------------------------------")
# print(df.shape)
# print("--------------------------------------------------------------------------")
# print(df.columns)
# print("--------------------------------------------------------------------------")
# print(df.index)
# print("--------------------------------------------------------------------------")
# print(df.info())
# print("--------------------------------------------------------------------------")
# print(df.describe())
# print("--------------------------------------------------------------------------")
# print(df.sort_values("ID",ascending=False))
# print("--------------------------------------------------------------------------")
# total=df.groupby("Department")["Salary"].sum()
# print(total)

# df=pd.read_csv("null.csv")
# print(df)
# print("--------------------------------------------------------------------------")
# print(df.isnull())
# print("--------------------------------------------------------------------------")
# print(df.isnull().sum())
# print("--------------------------------------------------------------------------")
# print(df.fillna(0))
# print("--------------------------------------------------------------------------")
# print(df.fillna("Unknown"))
# print("--------------------------------------------------------------------------")
# df["Salary"]=df["Salary"].fillna(df["Salary"].mean())
# print(df)
 

# import pandas as pd
# df=pd.read_csv("1000_persons.csv")
# print(df)
# print(df)

# import matplotlib.pyplot as plt
# x=[1,2,3,4,5]
# y=[1,2,3,4,5]
# plt.plot(x,y)
# plt.show()

# import matplotlib.pyplot as plt
# player=["rohit","virat","sachin","abd"]
# Truns=[89,76,90,87]
# plt.plot(player,Truns)
# plt.plot(player,Truns,linewidth=1,linestyle="--",color="black",marker="*")
# plt.barh(player,Truns,color="yellow")
# plt.pie(Truns,labels=player)
# plt.scatter(player,Truns,color="red",marker="*")
# plt.hist(Truns)
# plt.grid()

# plt.title("overview")
# plt.xlabel("cricketer name")
# plt.ylabel("today score")
# plt.show()

# import numpy as np
# data=np.array([[2,6,4,3],[6,4,7,5],[5,8,7,5],[6,8,3,5]])
# plt.imshow(data)
# plt.colorbar()
# plt.show()



