# ch32_5.py
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
import numpy as np

# 绘制 cos 波形, 这个函数将被重复调用
def animate(i):
    line.set_ydata(np.cos(x - i / 50))  # 更新 line 变数
    return line,
# 建立动画需要的 Figure 对象和轴对象 ax
fig, ax = plt.subplots()
# 建立 x 数据
x = np.arange(0, 2*np.pi, 0.01)
# 建立 line 变量
line, = ax.plot(x, np.cos(x))
# interval = 20, 相当于每隔 20 毫秒执行 animate()动画 
ani = FuncAnimation(fig, animate,
                    frames=200,
                    interval=20)
plt.show()



