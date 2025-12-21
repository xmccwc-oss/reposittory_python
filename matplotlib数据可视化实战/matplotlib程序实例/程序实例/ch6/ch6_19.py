# ch6_19.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
# 建立子图 1
x = np.linspace(0, 2*np.pi, 300)
ax1 = plt.subplot(121)          
ax1.plot(x, np.sin(x**2),'b')
# 建立子图 2
ax2 = plt.subplot(122,sharey=ax1)       # 共享 y 轴    
ax2.plot(x, 1+np.sin(x**2),'g--')
ax2.tick_params('y',labelleft=False)    # 取消显示刻度标签
plt.suptitle("共享 y 轴")
plt.show()




