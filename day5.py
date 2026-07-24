# import numpy as np
# a=np.array([30,65,34,65])
# b=np.sqrt(a)
# print(b)
# c=np.abs(a)
# print(c)
# d=np.cos(a)
# print(d)
# e=np.exp(a)
# print(e)
# print(a.reshape(2,2))
# f=np.zeros((3,4))
# print(f)

# a=np.array([[[2,5,4],[2,4,6],[6,8,9]]])
# print(a.shape)
# print(a.size)
# print(a.ndim)
# b=a.copy()
# a[0]=45
# print(b)
# print(a)

# marks=np.array([3,6,5,3,5])
# print("average=",np.mean(marks))

# salary=np.random.randint(30000,100000,50)
# print(salary)
# print("average salary=",np.mean(salary))
# print("maximum salalry=",np.max(salary))
# print("lowest salary=",np.min(salary))
# print("diff=",np.max(salary)-np.min(salary))
# inc5=salary+0.05
# print("salary after 5 precent increment=",inc5)
# print("difference in maximum salary before vs after=",np.max(inc5)-np.max(salary))


# students = [
#     ["Rahul", 78, 85, 90, 88, 76],
#     ["Shyam", 67, 72, 80, 75, 69],
#     ["Aman", 91, 89, 95, 93, 90],
#     ["Rohit", 70, 68, 74, 72, 71],
#     ["Priya", 88, 92, 85, 90, 89],
#     ["Neha", 76, 81, 79, 84, 80],
#     ["Ankit", 65, 70, 68, 66, 72],
#     ["Pooja", 95, 94, 96, 98, 97],
#     ["Karan", 82, 79, 84, 81, 83],
#     ["Sneha", 89, 87, 91, 90, 88]
# ]
# print(students)

# import pandas as pd
# se=pd.Series([4,67,3,6,7,5,3])
# print(se)

# df=pd.read_csv("50emp.csv")
# print(df)
# print(df.tail(2))
# print(df.head(2))
# print(df.shape)
# print(df.columns)
# marks=pd.Series([80,90,75],index=["A","B","C"])
# print(marks)
# print(type(marks))

import pandas as pd
df=pd.read_csv("50_employees_with_null_values.csv")
# print(df)
# print(df[(df["Salary"]>50000)&(df["Department"]=="IT")])
# print(df.sort_values("Salary"))
# print(df.describe())
# print(df.info())
# print(df.groupby("Department")["Salary"].mean())
# total=df.groupby("Department")["Salary"].mean()
# print()
# print(total["IT"])
# print(df.isnull())



