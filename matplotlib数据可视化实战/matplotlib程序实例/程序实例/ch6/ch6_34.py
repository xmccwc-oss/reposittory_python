# ch6_34.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
x = np.linspace(0, 2*np.pi, 300)
y = np.sin(x)
fig, (ax1,ax2) = plt.subplots(1,2,subplot_kw=dict(projection='polar'))
ax1.plot(x, y)
ax1.set_title("极坐标 Sin 图",fontsize=12)
ax2.plot(x, y ** 2)
ax2.set_title('极坐标 Sin 平方图',fontsize=12)
plt.tight_layout()                      # 紧缩布局
plt.show()




