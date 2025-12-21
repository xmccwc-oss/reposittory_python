# ch14_13.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
np.random.seed(10)
mu = 0                                                  # 平均值
sigma = 1                                               # 标准偏差
s = np.random.randn(10000)                              # 随机数
bins = 30
count, bins, ignored = plt.hist(s, bins, density=True)  # 直方图
# 绘制折线图
plt.plot(bins, 1/(sigma * np.sqrt(2 * np.pi)) *
         np.exp( - (bins - mu)**2 / (2 * sigma**2) ),
         linewidth=2, color='r')
plt.title('常态分布 ' + r'$\mu=0, \sigma=1$',fontsize=16) 
plt.show()













