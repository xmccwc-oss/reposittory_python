# ch21_2.py
import matplotlib.pyplot as plt
  
# 事先定义间断直方图数据 1 
x_1 = [(2, 4), (9, 6)]
y_1 = (2, 3) 
# 绘制间断直方图 1
plt.broken_barh(x_1, y_1, facecolors ='m')
# 事先定义间断直方图数据 2  
x_2 = [(5, 1), (8, 3), (12, 6)]
y_2 = (6, 3) 
# 绘制间断直方图 2
plt.broken_barh(x_2, y_2, facecolors ='g')
plt.xlabel('x-label')
plt.ylabel('y-label')
plt.title('Broken_barh()',fontsize=16,color='b')
plt.show()



      
