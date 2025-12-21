# ch9_14.py
import matplotlib.pyplot as plt
import numpy as np

np.random.seed(10)                          # 固定随机数
N = 50                                      # 散点的数量
r = 0.5                                     # 边界线boundary半径
x = np.random.rand(N)                       # 随机的 x 坐标点
y = np.random.rand(N)                       # 随机的 y 坐标点
area = np.random.randint(20,100,N)          # 散点大小
colorused = ['b','c','g','k','m','r','y']   # 定义颜色
colors = []
for i in range(N):                          # 随机设定 N 个颜色
    colors.append(np.random.choice(colorused))

r1 = np.sqrt(x ** 2 + y ** 2)               # 计算距离
area1 = np.ma.masked_where(r1 < r, area)    # 边界线 0.5 内区域屏蔽
area2 = np.ma.masked_where(r1 >= r, area)   # 边界线 0.5 (含)外区域屏蔽
# 大于或等于 0.5 绘制星形, 小于 0.5 绘制圆形
plt.scatter(x, y, s=area1, marker='*', c=colors)
plt.scatter(x, y, s=area2, marker='o', c=colors)
# 计算 0.5Pi 之弧度, 依据弧度产生的坐标点绘制边界线
radian = np.arange(0, np.pi / 2, 0.01)
plt.plot(r * np.cos(radian), r * np.sin(radian))    # 绘制边界线
plt.xticks(np.arange(0,1.1,step=0.1))
plt.yticks(np.arange(0,1.1,step=0.1))
plt.show()




