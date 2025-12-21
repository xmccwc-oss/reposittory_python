# ch27_4.py
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
fig,ax = plt.subplots(2,2)
# 建立 ax[0,0] 内容
circle = Circle((2.5,2.5),radius=2,facecolor="w",edgecolor="r")
ax[0,0].add_patch(circle)               # 将circle对象加入ax[0,1]轴对象
ax[0,0].set_xlim(0,5)
ax[0,0].set_ylim(0,5)
ax[0,0].set_title('绘制圆')
# 建立 ax[0,1] 内容
rect = ax[0,1].patch                    # 建立patch对象
rect.set_facecolor("m")                 # 设定patch对象内部颜色是品红色
circle = Circle((2.5,2.5),radius=2,facecolor="lightyellow",edgecolor="r")
ax[0,1].add_patch(circle)               # 将circle对象加入ax[0,1]轴对象
ax[0,1].set_xlim(0,5)
ax[0,1].set_ylim(0,5)
ax[0,1].set_aspect("equal")
ax[0,1].set_title('绘制圆 + 矩形框, 轴长度单位相同\n自定义轴长度')
# 建立 ax[1,0] 内容
rect = ax[1,0].patch                    # 建立patch对象
rect.set_facecolor("g")                 # 设定patch对象内部颜色是绿色
circle = Circle((2.5,2.5),radius=2,facecolor="lightyellow",edgecolor="r")
ax[1,0].add_patch(circle)               # 将circle对象加入ax[0,1]轴对象
ax[1,0].axis("equal")
ax[1,0].set_title('绘制圆 + 矩形框, 轴长度单位相同\n矩形框内部是绿色')
# 建立 ax[1,1] 内容
rect = ax[1,1].patch                    # 建立patch对象
rect.set_facecolor("b")                 # 设定patch对象内部颜色是蓝色
circle = Circle((2.5,2.5),radius=2,facecolor="lightyellow",edgecolor="r")
ax[1,1].add_patch(circle)               # 将circle对象加入ax[0,1]轴对象
ax[1,1].axis("equal")
ax[1,1].set_title('绘制圆 + 矩形框, 轴长度单位相同\n矩形框内部是蓝色')
plt.tight_layout()
plt.show()






