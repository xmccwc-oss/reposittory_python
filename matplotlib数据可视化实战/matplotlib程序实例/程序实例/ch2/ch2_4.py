# ch2_4.py
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 500)    # 建立含500个元素的数组
y = np.sin(x)                       # sin函数
plt.plot(x, y)                      
plt.show()





