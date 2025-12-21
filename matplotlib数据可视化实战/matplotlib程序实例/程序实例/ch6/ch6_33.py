# ch6_33.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
ax = plt.subplot(projection='polar')
r = np.arange(0, 1, 0.001)
theta = 2 * 2*np.pi * r
ax.plot(theta, r, 'm', lw=3)
plt.title("极坐标图表",fontsize=16)
plt.tight_layout()      # 图表标题可以紧缩布局
plt.show()




