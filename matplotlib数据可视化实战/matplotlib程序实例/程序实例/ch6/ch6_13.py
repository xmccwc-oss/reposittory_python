# ch6_13.py
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(0, 2*np.pi, 500)
y = np.sin(x**2)
ax = plt.subplot()      # 回传子图物件
ax.plot(x, y)           # 使用子图对象调用plot()函数
ax.set_title("Sin function")
ax.set_xlabel("x")
ax.set_ylabel("y")
plt.show()




