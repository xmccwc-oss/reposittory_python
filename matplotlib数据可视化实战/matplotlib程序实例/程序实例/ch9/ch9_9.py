# ch9_9.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"] 
np.random.seed(5)                                       # 固定随机数
x = np.random.rand(10)
y = np.random.rand(10)
colors = np.array(['b','c','g','k','m','r','y','pink','purple','orange'])
# 建立 1 x 3 的子图
fig, axs = plt.subplots(nrows=1, ncols=3, sharex=True, sharey=True)
# 建立多边形标记
axs[0].scatter(x, y, s=75, c=colors, marker=(5, 0))
axs[0].set_title("多边形marker=(5, 0)")
axs[0].axis('square')                                   # 建立矩形子图
# 建立星形标记
axs[1].scatter(x, y, s=75, c=colors, marker=(5, 1))
axs[1].set_title("星状形marker=(5, 1)")
axs[1].axis('square')                                   # 建立矩形子图
# 建立钻石标记
axs[2].scatter(x, y, s=75, c=colors, marker=(5, 2))
axs[2].set_title("钻石形marker=(5, 2)")
axs[2].axis('square')                                   # 建立矩形子图
plt.tight_layout()
plt.show()




