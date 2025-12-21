# ch30_13.py
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D             
import numpy as np

def f(x, y):                                # 曲面函数
    return np.sin(np.sqrt(x ** 2 + y ** 2))

fig = plt.figure()                  
ax = Axes3D(fig)                            # 建立 3D 轴对象

X = np.arange(-3, 3, 0.1)                   # 曲面 X 区间
Y = np.arange(-3, 3, 0.1)                   # 曲面 Y 区间
X, Y = np.meshgrid(X, Y)                    # 建立取样数据
ax.plot_surface(X, Y, f(X,Y), cmap='seismic') # 绘制 3D 图
ax.set_xlabel('x', color='b')
ax.set_ylabel('y', color='b')
ax.set_zlabel('z', color='b')
ax.view_init(60,45)                         # 设定 3D 视角
plt.show()

















