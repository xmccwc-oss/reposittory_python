# ch2_12_1.py
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 500)    # 建立含500个元素的数组
y1 = np.sin(x)                      # sin函数
y2 = np.cos(x)                      # cos函数
plt.plot(x, y1, color='tab:orange') # 设定 orange           
plt.plot(x, y2, color='tab:purple') # 设定 purple
plt.show()





