# ch6_12_1.py
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 500)    # 建立含500个元素的数组
y1 = np.sin(x)                      # sin函数
y2 = np.cos(x)                      # cos函数
ax = plt.subplot()
ax.plot(x, y1, lw = 2)              # 线条宽度是 2
ax.plot(x, y2, linewidth = 5)       # 线条宽度是 5                
plt.show()





