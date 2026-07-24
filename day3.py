#example 1
 
# file=open("50grp.txt","r")
# print(file.read())
# file.close

#example 2

# file=open("50grp.txt","r")
# print(file.read())
# file.close()
 
#example 3

# class student:
#     pass
# stud1=student()
# stud2=student()
# stud3=student()
# stud1.name="rahul"
# stud2.name="rohit"
# stud3.name="shyam"
# print(stud2.name)

#example 4

# class student:
#     def __init__(self,name,age):
#         self.name=name
#         self.age=age
# stud1=student("sd",19)
# stud2=student("gd",20)
# stud3=student("kd",21)
# stud3=student("kd",21)
# stud3=student("kd",21)
# print(stud1.name,stud1.age)
# print(stud2.name,stud2.age)
# print(stud3.name,stud3.age)

#EXAMPLE 5

# class student:
#     def __init__(self,name,roll,age):
#         self.name=name
#         self.roll=roll
#         self.age=age
# stud1=student("ab",23,25)
# stud2=student("hg",54,24)
# print(stud1.name, stud1.roll, stud1.age)
# print(stud2.name,stud2.roll,stud2.age)

#example 6

# class overall:
#     def __init__(self,mat1,mat2,mat3):
#         self.mat1=mat1
#         self.mat2=mat2
#         self.mat3=mat3
# team1=overall(23,54,65)
# team2=overall(23,65,98)
# team3=overall(90,78,43)
# print(team1.mat1,team1.mat2,team1.mat3)










#example 9 

# marks={"s1":89,"s2":67,"s3":56,"s4":89,"s5":90,"s6":34,"s7":98,"s8":24,"s9":78,"s10":88}


#example 10

# import keyword
# print(keyword.kwlist)

#example 11
# 
# # import numpy as np
# a=np.array([10,20,30,40])
# print(a)

#example 12

# import numpy as np
# a=np.array([1,3,5,6,67])
# print(a)
# print(a.ndim)

#example 13

# import numpy as np
# a=np.array([[21,54,64,6,57],[434,64675,353,477,24]])
# print(a)
# print(a.ndim)

#example 14

# import numpy as np
# d=np.array([[[4,53564,465,6436,6],[352,5364,4636363,6,87],[352536,346464,363,363,23]]])
# print(d)
# print(d.ndim)

#example 15

# import numpy as np
# r=np.array([[[[2,5,4,3,1],[6,5,7,4,6],[4,7,5,1,5],[3,6,4,7,4]]]])
# print(r)
# print(r.size)
# print(r.shape)
# print(r.ndim)
# print(r.dtype)

#example 16

# import numpy as np
# a=np.ones((2,3))
# print(a)
# a=np.eye(4)

# print(a)

#example 17

# import numpy as np
# a=np.arange(1,17)
# print(a)
# b=a.reshape(4,4)
# print(b)

#example 18

# import numpy as np
# d=np.array([[[1,2],[3,4],[3,7]]])
# print(d.flatten())
# print(d[0])

#example 19

# import numpy as np
# a=np.array([2,6,5,4])
# b=np.array([3,7,6,4])
# print(a+b)
# print(a-b)
# print(a*b)
# print(a/b)
# print(a%b)

#example 20
# import numpy as np
# a=np.array([20,45,55,60,75])
# b=a[a>50]
# print(b)

#example 21

# a=int(input("enter the value of a:"))
# b=int(input("enter the value of b :"))
# c=input("enter your operator:")
# if(c=="+"):
#     print(a+b)

#example 22

import numpy as np
a=np.arange(1,21)
print(a)
b=a.reshape(4,5)
print(b)

