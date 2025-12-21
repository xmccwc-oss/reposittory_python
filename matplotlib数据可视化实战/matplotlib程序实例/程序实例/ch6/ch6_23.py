# ch6_23.py
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
plt.rcParams["figure.facecolor"] = "lightyellow"
fsize = 24                  # 字号                           
ax = plt.subplot()          # 建立图表
ax.plot([1, 3])             # 绘制图表
ax.set_xlabel('x 坐标', fontsize=fsize)
ax.set_ylabel('y 坐标', fontsize=fsize)
ax.set_title('资料布局', fontsize=fsize)
plt.tight_layout()          # 紧凑布局
plt.show()



