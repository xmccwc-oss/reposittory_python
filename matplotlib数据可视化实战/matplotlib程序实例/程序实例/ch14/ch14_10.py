# ch14_10.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
mu = 100                                # 均值
sigma = 15                              # 标准偏差
np.random.seed(10)
s = np.random.normal(mu, sigma, 10000)  # 随机数
bins = 30
plt.hist(s, bins, density=True)         # 直方图

plt.xlabel('智商指数',color='b')
plt.ylabel('机率',color='b')
plt.title('智商IQ指标直方图',color='m')
plt.text(120,0.02,r'$\mu=100,\ \sigma=15$',color='b')
plt.grid(True)
plt.show()












