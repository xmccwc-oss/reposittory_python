# ch27_8.py
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
import numpy as np

np.random.seed(10)                          # 随机数种子
num = 100                                   # 建立 100 个椭圆
ells = [Ellipse(xy=np.random.rand(2) * 10,  # 随机数产生椭圆中心xy
                width=np.random.rand(),     # 随机数产生水平轴直径
                height=np.random.rand(),    # 随机数产生垂直轴直径
                angle=np.random.rand()*360) # 随机数产生炫转角度
                for i in range(num)]        # 执行 num 次

fig, axes = plt.subplots(subplot_kw={'aspect':'equal'})
# 将椭圆对象加入轴对象, 同时格式化所有椭圆对象
for e in ells:                              
    axes.add_artist(e)                      # 将椭圆对象加入轴对象
    e.set_clip_box(axes.bbox)               # 撷取椭圆
    e.set_alpha(np.random.rand())           # 随机数产生透明度
    e.set_facecolor(np.random.rand(3))      # 建立随机数颜色   
# 设定显示空间
axes.set_xlim(0, 10)
axes.set_ylim(0, 10)
plt.show()







