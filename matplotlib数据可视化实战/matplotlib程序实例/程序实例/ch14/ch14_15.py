# ch14_15.py
import matplotlib.pyplot as plt
import numpy as np
import seaborn as sns

s = np.random.uniform(size=10000)   # 随机数
plt.hist(s, 30, density=True)       # 直方图
sns.kdeplot(s)                      # 核密度估计图
plt.show()












