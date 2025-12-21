# ch29_11.py
import matplotlib.pyplot as plt
import numpy as np

fig = plt.figure()
ax = fig.add_subplot(projection='3d')
N = 150
# 建立折线用的 3D 坐标数据
z = np.linspace(0, 20, N)
x1 = np.cos(z)
y1 = np.sin(z)
# 绘制 3D 折线
ax.plot(x1, y1, z, color='m', label='plot')

# 建立散点用的 3D 坐标数据, z 则沿用
x2 = np.cos(z) + np.random.randn(N) * 0.1
y2 = np.sin(z) + np.random.randn(N) * 0.1
# 绘制 3D 散点
ax.scatter(x2,y2,z,c=z,cmap='hsv',label='scatter')

ax.legend()
plt.show()





