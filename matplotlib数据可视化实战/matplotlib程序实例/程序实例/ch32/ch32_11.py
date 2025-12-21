# ch32_11.py
from matplotlib.animation import ArtistAnimation  
import matplotlib.pyplot as plt  
import numpy as np  

# 建立动画需要的 Figure 对象和轴对象
fig, ax = plt.subplots()
# 建立图像数值
def f(x, y):
    return np.sin(x) + np.cos(y) * 2    # 数值相加变成矩阵
# 建立 x 和 y 数组
x = np.linspace(0, 2 * np.pi, 120)
y = np.linspace(0, 2 * np.pi, 120).reshape(-1, 1)
# 建立图像列表 pict, 每一列皆是一个frame
picts = []
# for 循环填满 60 个图像
for i in range(60):
    x += np.pi / 2                      # 建立图像数组 x
    y += np.pi / 25                     # 建立图像数组 y
    pict = ax.imshow(f(x, y), cmap='hsv')
    if i == 0:                          # 绘制索引 0
        ax.imshow(f(x, y), cmap='hsv')  
    picts.append([pict])                # 图像储存到列表
# interval = 20, 相当于每隔 0.1 秒执行 animate()动画    
ani = ArtistAnimation(fig, picts,
                      interval=100,
                      repeat_delay=500,
                      repeat=False)
plt.axis('off')
plt.show()




