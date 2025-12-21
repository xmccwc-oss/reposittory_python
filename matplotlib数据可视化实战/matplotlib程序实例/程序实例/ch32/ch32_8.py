# ch32_8.py
from matplotlib.animation import FuncAnimation 
import matplotlib.pyplot as plt  
import numpy as np  

# 输出矩阵图像, 这个函数将被重复调用
def animate(i):
    pict = np.random.rand(8,8)
    ax.imshow(pict, cmap='jet')
# 建立动画需要的 Figure 对象和轴对象       
fig, ax = plt.subplots()
# interval = 50, 相当于每隔 0.05 秒执行 animate()动画
anim = FuncAnimation(fig,animate,frames=50,interval=50)
ax.set_axis_off()
plt.show()




