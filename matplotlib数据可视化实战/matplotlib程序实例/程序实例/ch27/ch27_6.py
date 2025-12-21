# ch27_6.py
import matplotlib.pyplot as plt
from matplotlib.patches import Ellipse

# 建立轴单位长度相同的 axes 轴对象
figure, axes = plt.subplots(subplot_kw={'aspect':'equal'})     
center = (0,0)                      # 椭圆中心
width = 4                           # 椭圆水平轴直径
height = 2                          # 椭圆垂直轴直径
ellip = Ellipse(xy=center,
                width=width,
                height=height)      # 绘制椭圆
axes.add_artist(ellip)              # 将对象加入轴对象
axes.set_xlim(-3,3)
axes.set_ylim(-2,2)
plt.show()






