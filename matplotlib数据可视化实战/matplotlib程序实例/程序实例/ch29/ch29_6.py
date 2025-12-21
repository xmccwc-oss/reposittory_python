# ch29_6.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
np.random.seed(10)
x_heights = np.random.randint(120,190,50)
y_weights = np.random.randint(30,100,50)
z_ages = np.random.randint(low=10,high=35,size=50)
# 性别标签 1 是男生, 0 是女生
gender = np.random.choice([0, 1],50)   
# 建立轴对象
fig = plt.figure()
ax = fig.add_subplot(projection='3d')
# 绘制散点图
ax.scatter(x_heights,y_weights,z_ages,c=gender)
ax.set_xlabel('身高 (单位 : 公分)',color='m')
ax.set_ylabel('体重 (单位 : 公斤)',color='m')
ax.set_zlabel('年龄 (单位 : 岁',color='m')
ax.set_title('不同年龄体重与身高分布图',fontsize=16,color='b')
plt.show()



 

