# ch13_8.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
fig = plt.figure()
ax = fig.add_axes([0.15,0.15,0.7,0.7])
colors = ['b','g','r','y','c']
courses = ['C++','Java','Python','C#','PHP']
students = [45, 52, 66, 32, 39]
plt.barh(courses,students,color=colors)
plt.title("修课报表", fontsize=24, color='b')
plt.xlabel("修课人数", fontsize=12, color='b')
plt.ylabel("课程名称", fontsize=12, color='b')
plt.show()




      
