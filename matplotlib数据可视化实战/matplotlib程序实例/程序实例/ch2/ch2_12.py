# ch2_12.py
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 500)    # 建立含500个元素的数组
y1 = np.sin(x)                      # sin函数
y2 = np.cos(x)                      # cos函数
plt.plot(x,y1,color=((0/255,255/255,255/255,0.8)))  # 青色,透明度0.8            
plt.plot(x,y2,color=((255/255,0/255,0/255,0.2)))    # 红色,透明度0.2
plt.show()





