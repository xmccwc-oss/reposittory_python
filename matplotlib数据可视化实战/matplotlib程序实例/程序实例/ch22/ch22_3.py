# ch22_3.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
np.random.seed(10)
# 建立 200 个均匀分布的随机数
uniform = np.arange(-100, 100) 
fig, ax = plt.subplots(nrows=1,ncols=2,figsize =(8,4),sharey=True) 
ax[0].set_title('均匀分布')
ax[0].set_ylabel('观察值')
ax[0].violinplot(uniform,showmedians=True)
# 建立 200 个常态分布的随机数  
normal = np.random.normal(size = 200)*35  
ax[1].set_title('常态分布')
ax[1].violinplot(normal,showmedians=True)

plt.show()



      
