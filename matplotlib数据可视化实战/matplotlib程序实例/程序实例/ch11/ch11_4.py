# ch11_4.py
import matplotlib.pyplot as plt
import numpy as np

N= 5000
x = np.random.rand(N)
y = np.random.rand(N)
plt.scatter(x, y, c=x)
plt.colorbar(orientation='horizontal')  # 建立横向色彩条
plt.show()









