# ch3_29.py
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 500)    # 建立含500个元素的数组
y1 = np.sin(x)                      # sin函数
y2 = np.cos(x)                      # cos函数
sin_line, = plt.plot(x, y1,label="Sin",linestyle='--')                         
cos_line, = plt.plot(x, y2,label="Cos",lw=3)
sin_legend = plt.legend(handles=[sin_line], loc=1)  # 建立sin图表对象
plt.gca().add_artist(sin_legend)    # 手动将sin图例加入图表
plt.legend(handles=[cos_line], loc=4)               # 建立cos图表
plt.show()





