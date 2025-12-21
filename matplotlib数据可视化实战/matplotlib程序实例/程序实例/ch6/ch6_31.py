# ch6_31.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
fig, ax = plt.subplots(2, 2)            # 建立4个子图
x = np.linspace(0, 2*np.pi, 300)
y = np.sin(x**2)
ax[0, 0].plot(x, y,'b')                 # 子图索引 0,0
ax[0, 0].set_title('子图[0, 0]')
ax[0, 1].plot(x, y,'g')                 # 子图索引 0,1
ax[0, 1].set_title('子图[0, 1]')
ax[1, 0].plot(x, y,'m')                 # 子图索引 1,0
ax[1, 0].set_title('子图[1, 0]')
ax[1, 1].plot(x, y,'r')                 # 子图索引 1,1
ax[1, 1].set_title('子图[1, 1]')
for a in ax.flat:
    a.set(xlabel='x 轴资料', ylabel='y 轴资料')
# 隐藏内侧的刻度标记与标签
for a in ax.flat:
    a.label_outer()
plt.tight_layout()                      # 紧缩布局
plt.show()





