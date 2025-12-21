# ch2_10.py
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 500)    # 建立含500个元素的数组
y1 = np.sin(x)                      # sin函数
y2 = np.cos(x)                      # cos函数
plt.plot(x, y1, color=('#00ffff'))  # 设定青色cyan            
plt.plot(x, y2, color=('#ff0000'))  # 设定红色red
plt.show()





