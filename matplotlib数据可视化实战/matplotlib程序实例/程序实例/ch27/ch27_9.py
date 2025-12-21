# ch27_9.py
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

# 建立轴单位长度相同的 ax 轴对象
figure, ax = plt.subplots(subplot_kw={'aspect':'equal'})     
center = (1,1)                      # 椭圆中心
width = 4                           # 椭圆水平轴直径
height = 2                          # 椭圆垂直轴直径
rect = Rectangle(xy=center,
                 width=width,
                 height=height,
                 facecolor='lightyellow',
                 edgecolor='b')     # 绘制矩形
ax.add_artist(rect)                 # 将对象加入轴对象
ax.set_xlim(0,6)
ax.set_ylim(0,4)
plt.show()
 





