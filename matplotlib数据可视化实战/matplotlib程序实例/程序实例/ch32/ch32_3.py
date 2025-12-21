# ch32_3.py
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# 建立最初化点的位置 
def init():
    dot.set_data(x[0], y[0])        # 更新红色点的数据
    return dot,
# 绘制 sin 波形, 这个函数将被重复调用
def animate(i):    
    dot.set_data(x[i], y[i])        # 更新红色点的数据
    return dot,

# 建立动画需要的 Figure 对象
fig = plt.figure()
N = 200
# 建立轴对象与设定大小
ax = plt.axes(xlim=(0, 2*np.pi), ylim=(-1.5, 1.5))
# 建立和绘制 sin 波形
x = np.linspace(0, 2*np.pi, N)
y = np.sin(x)
line, = ax.plot(x, y, color='g',linestyle='-',linewidth=3)
# 建立和绘制红点
dot, = ax.plot([],[],color='red',marker='o',
               markersize=15,linestyle='')
# interval = 20, 相当于每隔 20 毫秒执行 animate()动画
ani = FuncAnimation(fig=fig, func=animate,
                    frames=N,
                    init_func=init,
                    interval=20,
                    blit=True,
                    repeat=True)
plt.show()





