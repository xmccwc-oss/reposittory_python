# ch11_1.py
import matplotlib.pyplot as plt
import numpy as np

N = 1000                        # 数据数量
np.random.seed(10)              # 设定随机数种子值
x = np.random.normal(0, 1, N)   # 均值是 0, 标准偏差是 1
y = np.random.normal(0, 1, N)   # 均值是 0, 标准偏差是 1
color = x + y                   # 设定颜色列表是 x + y 数列结果
norm = plt.Normalize(vmin=-3, vmax=3)
plt.scatter(x,y,s=60,alpha=0.5,c=color,cmap='jet',norm=norm)
plt.xlim(-3, 3)
plt.xticks(())                  # 不显示 x 刻度
plt.ylim(-3, 3)
plt.yticks(())                  # 不显示 y 刻度
plt.colorbar()                  # 建立色彩条
plt.show()









