# ch3_17.py
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 500)    # 建立含500个元素的数组
y1 = np.sin(x)                      # sin函数
y2 = np.cos(x)                      # cos函数
plt.tick_params(axis='x',direction='in',color='b')
plt.tick_params(axis='y',length=10,direction='inout',color='g')
plt.plot(x, y1, color='c')          # 设定青色cyan            
plt.plot(x, y2, color='r')          # 设定红色red
plt.show()





