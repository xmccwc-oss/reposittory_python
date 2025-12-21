# ch21_3.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
# 定义间断直方图数据 1 
x_1 = [(0, 7), (20, 4)]         # 定义时间
y_1 = (90, 30)                  # 定义车速
plt.broken_barh(x_1, y_1, facecolors ='g')
# 定义间断直方图数据 2  
x_2 = [(7, 3), (17, 3)]         # 定义时间
y_2 = (40, 20)                  # 定义车速
plt.broken_barh(x_2, y_2, facecolors ='r')
# 定义间断直方图数据 3  
x_3 = [(10, 7)]                 # 定义时间
y_3 = (60, 30)                  # 定义车速
plt.broken_barh(x_3, y_3, facecolors ='b')
plt.xlabel('时间',fontsize=14,color='b')
plt.xticks(np.arange(0,25,step=4))
plt.ylabel('车速',fontsize=14,color='b')
plt.title('每天不同时段行车速度表',fontsize=16,color='b')
plt.show()



      
