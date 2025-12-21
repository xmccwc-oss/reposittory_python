# ch12_7.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
N = 5
np.random.seed(10)                  # 设定种子颜色值
src = np.random.random((N,N,3))     # 随机产生影像图数组数据
plt.figure()

plt.subplot(141)
plt.xticks(range(N))    # 绘制 x 轴刻度
plt.yticks(range(N))    # 绘制 y 轴刻度
plt.title('RGB色彩')
plt.imshow(src)

plt.subplot(142)
r = src.copy()          # 复制影像色彩数组
r[:,:,[1,2]] = 0        # 保留红色元素, 设定绿色和蓝色元素是 0
plt.xticks(range(N))    # 绘制 x 轴刻度
plt.yticks([])          # 隐藏绘制 y 轴刻度
plt.title('Red元素')
plt.imshow(r)

plt.subplot(143)
g = src.copy()          # 复制影像色彩数组
g[:,:,[0,2]] = 0        # 保留绿色元素, 设定红色和蓝色元素是 0
plt.xticks(range(N))    # 绘制 x 轴刻度
plt.yticks([])          # 隐藏绘制 y 轴刻度
plt.title('Green元素')
plt.imshow(g)

plt.subplot(144)
b = src.copy()          # 复制影像色彩数组
b[:,:,[0,1]] = 0        # 保留蓝色元素, 设定红色和绿色元素是 0
plt.xticks(range(N))    # 绘制 x 轴刻度
plt.yticks([])          # 隐藏绘制 y 轴刻度
plt.title('Blue元素')
plt.imshow(b)
plt.show()



