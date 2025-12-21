# ch2_19_3.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
x = np.linspace(0, 2*np.pi, 500)    # 建立含500个元素的数组
y1 = np.sin(x)                      # sin函数
y2 = np.cos(x)                      # cos函数
plt.plot(x, y1, color='c')          # 设定青色cyan            
plt.plot(x, y2, color='r')          # 设定红色red
plt.title('Sin和Cos函数图')
plt.show()





