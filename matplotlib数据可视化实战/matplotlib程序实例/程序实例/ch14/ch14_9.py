# ch14_9.py
import matplotlib.pyplot as plt
import numpy as np

mu = 0                                  # 均值
sigma = 1                               # 标准偏差
np.random.seed(10)
s = np.random.normal(mu, sigma, 10000)  # 随机数
bins = 30
plt.hist(s, bins, density=True)         # 直方图
plt.show()












