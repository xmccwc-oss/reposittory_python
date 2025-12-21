# ch2_6_3.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams['lines.linewidth'] = 9 # 设定线条宽度
x = np.linspace(0, 2*np.pi, 500)    # 建立含500个元素的数组
y1 = np.sin(x)                      # sin函数
y2 = np.cos(x)                      # cos函数
plt.plot(x, y1, zorder=3)           # 绘制sin, zorder是 3
plt.plot(x, y2, zorder=2)           # 绘制cos, zorder是 2                
plt.show()





