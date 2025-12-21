# ch6_27_1.py
import matplotlib.pyplot as plt
import numpy as np

fig, ax = plt.subplots(1, 2)            # 建立2个子图
x = np.linspace(0, 2*np.pi, 300)
y = np.sin(x**2)
ax[0].plot(x, y,'b')                    # 子图索引 0 
ax[1].plot(x, y,'g')                    # 子图索引 1
plt.tight_layout()                      # 紧缩布局
plt.show()




