# ch3_32_1.py
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 500)    # 建立含500个元素的数组
y1 = np.sin(x)                      # sin函数
y2 = np.cos(x)                      # cos函数
plt.plot(x, y1, label='Sin')                    
plt.plot(x, y2, label='Cos')
plt.legend()
plt.grid(axis='y')                  # 显示网格线
plt.show()




