# ch27_7.py
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse
import numpy as np

angle = 30                              # 炫转角度
angles = np.arange(0, 180, angle)       # 建立角度数组
# 建立轴单位长度相同的 axes 轴对象
fig, axes = plt.subplots(subplot_kw={'aspect': 'equal'})
center = (0,0)                          # 椭圆中心
width = 4                               # 椭圆水平轴直径
height = 2                              # 椭圆垂直轴直径
for angle in angles:                    # 绘制系列椭圆
    ellip = Ellipse(center,width,height,angle,
                    facecolor='g',alpha=0.2)
    axes.add_artist(ellip)              # 加入ellip对象
axes.set_xlim(-2.2, 2.2)
axes.set_ylim(-2.2, 2.2)
plt.show()








