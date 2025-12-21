# ch27_13.py
import matplotlib.pyplot as plt
import matplotlib.patches as patch
  
fig = plt.figure()
ax = fig.subplots()
# 绘制椭圆
xy = (2, 1.5)                       # 定义 xy
arc0 = patch.Arc(xy,2,1)            # 使用 Arc 绘制椭圆
# 绘制圆弧
arc1 = patch.Arc(xy,3,1.5,          # xy, width, height
                 theta1=0,          # 圆弧起始角度
                 theta2=120,        # 圆弧结束角度
                 ec='g',            # 绿色线
                 lw=10)             # 线宽是 10
arc2 = patch.Arc(xy,3,1.5,          # xy, width, height
                 theta1=120,        # 圆弧起始角度
                 theta2=180,        # 圆弧结束角度
                 ec='r',            # 红色线
                 linestyle = '--',  # 虚线
                 lw=5)              # 线宽是 5
arc3 = patch.Arc(xy,3,1.5,          # xy, width, height
                 theta1=180,        # 圆弧起始角度
                 theta2=300,        # 圆弧结束角度
                 color='b',         # 蓝色线
                 lw=10)             # 线宽是 10
arc4 = patch.Arc(xy,3,1.5,          # xy, width, height
                 theta1=300,        # 圆弧起始角度
                 theta2=360,        # 圆弧结束角度
                 ec='m',            # 品红色
                 linestyle = '-.',  # 虚点线
                 lw=5)              # 线宽是 5
for arc in (arc0, arc1, arc2, arc3, arc4):
    ax.add_patch(arc)
ax.axis([0,4,0,3])  
ax.set_aspect(1)                    # 1与'equal'效果相同  
plt.show()






