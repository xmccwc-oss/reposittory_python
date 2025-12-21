# ch27_12.py
import matplotlib.pyplot as plt
import matplotlib.patches as patch
  
fig = plt.figure()
ax = fig.add_subplot(111)
  
rect1 = patch.Rectangle((-150, -200),   # 矩形 xy
                        400, 150,       # width, height
                        color ='g')     # 矩形是绿色 
rect2 = patch.Rectangle((-100, 10),     # 矩形 xy
                        400, 200,       # width, height
                        color ='m')     # 矩形是品红色
rect3 = patch.Rectangle((-300, -50),    # 矩形 xy
                        100, 200,       # width, height
                        color ='y')     # 矩形是浅黄色
ax.add_patch(rect1)                     # 将 rect1 加入轴对象
ax.add_patch(rect2)                     # 将 rect2 加入轴对象
ax.add_patch(rect3)                     # 将 rect3 加入轴对象
plt.xlim([-400, 400])
plt.ylim([-300, 300]) 
plt.show()






