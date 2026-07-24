# from sklearn.linear_model import LinearRegression
# house size 
# x=[[1000],[1200],[1500],[1800]]

# house price in lakhs
# y=[40,50,65,80]
# model=LinearRegression()
# model.fit(x,y)
# prediction=model.predict([[2000]])
# print("predicted price",prediction[0],"Lakh")



import numpy as np
from sklearn.cluster import KMeans
data=np.array([[2,3],[3,4],[10,12],[11,13]])
model=KMeans(n_clusters=2, random_state=42)
model.fit(data)
print("Cluster Labels:")
print(model.labels_)
