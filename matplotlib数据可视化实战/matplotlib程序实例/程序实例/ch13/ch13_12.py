# ch13_12.py
import numpy as np
import matplotlib.pyplot as plt

np.random.seed(10)
N = 20                                      # 长条个数
theta = np.linspace(0.0, 2 * np.pi, N)      # 角度个数  
radius = 10 * np.random.rand(N)             # 半径个数
width = np.pi / 4 * np.random.rand(N)       # 宽度个数
colors = plt.cm.hsv(radius / 10)            # 色彩个数
ax = plt.subplot(projection='polar')        # 建立子图
# 绘制极坐标直方图
ax.bar(theta,radius,width,bottom=0.0,alpha=0.8,color=colors)
plt.show()


