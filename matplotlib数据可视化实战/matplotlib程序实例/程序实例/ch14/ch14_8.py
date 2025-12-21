# ch14_8.py
import matplotlib.pyplot as plt
import numpy as np

np.random.seed(10)
# 平均值 = 0.0, 标准偏差 = 1 的随机数
s = np.random.randn(10000)              # 随机数
bins = 300
plt.hist(s, bins, density=True)         # 直方图
plt.show()













