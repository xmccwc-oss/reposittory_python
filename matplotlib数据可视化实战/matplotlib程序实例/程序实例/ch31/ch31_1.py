# ch31_1.py
import matplotlib.pyplot as plt
import numpy as np

fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')

np.random.seed(10)              # 随机数种子值

colors = ['m', 'r', 'g', 'b']   # 不同平面的颜色
yticks = [3, 2, 1, 0]           # y 坐标平面
ax.set_yticks(yticks)           # 设定 y 轴刻度标记
# 依次在 y = 3, 2, 1, 0 平面绘制直方图
for c, k in zip(colors, yticks):
    left = np.arange(12)        # 建立 x 轴坐标 
    height = np.random.rand(12) # 建立长条高度
    ax.bar(left, height, zs=k, zdir='y', color=c, alpha=0.8) 
ax.set_xlabel('X',color='b')
ax.set_ylabel('Y',color='b')
ax.set_zlabel('Z',color='b')
plt.show()

















