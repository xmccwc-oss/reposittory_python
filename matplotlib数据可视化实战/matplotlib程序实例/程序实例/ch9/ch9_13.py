# ch9_13.py
import matplotlib.pyplot as plt
import numpy as np

np.random.seed(10)                          # 固定随机数
N = 50                                      # 散点的数量
r = 0.5                                     # 边界线boundary半径
x = np.random.rand(N)                       # 随机的 x 坐标点
y = np.random.rand(N)                       # 随机的 y 坐标点
area = []
for i in range(N):                          # 建立散点区域数组
    area.append(30)
colorused = ['b','c','g','k','m','r','y']   # 定义颜色
colors = []
for i in range(N):                          # 随机设定 N 个颜色
    colors.append(np.random.choice(colorused))

area1 = np.ma.masked_where(x < r, area)     # 边界线 0.5 内区域屏蔽
area2 = np.ma.masked_where(x >= r, area)    # 边界线 0.5 (含)外区域屏蔽
# 大于或等于 0.5 绘制星形, 小于 0.5 绘制圆形
plt.scatter(x, y, s=area1, marker='*', c=colors)
plt.scatter(x, y, s=area2, marker='o', c=colors)
# 绘制边界线
plt.plot((0.5,0.5),(0,1.0))                 # 绘制边界线
plt.xticks(np.arange(0,1.1,step=0.1))
plt.yticks(np.arange(0,1.1,step=0.1))
plt.show()




