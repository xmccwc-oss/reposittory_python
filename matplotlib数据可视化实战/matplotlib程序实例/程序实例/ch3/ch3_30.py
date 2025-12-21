# ch3_30.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
# 正常显示
x1 = np.linspace(-1.5,1.5,31)
y1 = np.cos(x1)**2

# 移除 y1 > 0.6 的点
x2 = x1[y1 <= 0.6]
y2 = y1[y1 <= 0.6]

# 屏蔽 y1 > 0.7 的点
y3 = np.ma.masked_where(y1 > 0.7, y1)

# 将 y1 > 0.8 的点设为 NaN
y4 = y1.copy()
y4[y4 > 0.8] = np.nan

plt.plot(x1*0.1, y1, 'o-', label='正常显示')
plt.plot(x2*0.4, y2, 'o-', label='移除点')
plt.plot(x1*0.7, y3, 'o-', label='屏蔽点')
plt.plot(x1*1.0, y4, 'o-', label='将点设为NaN')
plt.legend()
plt.title('Cos函数显示与遮蔽点的应用')
plt.show()





