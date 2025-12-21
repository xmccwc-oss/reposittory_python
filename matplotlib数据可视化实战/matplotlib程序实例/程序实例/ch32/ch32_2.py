# ch32_2.py
import matplotlib.pyplot as plt  
import numpy as np  
from matplotlib.animation import FuncAnimation   

# 建立最初化的 line 数据 (x, y)  
def init():  
    line.set_data([], [])  
    return line,
# 绘制 sin 波形, 这个函数将被重复调用
def animate(i):        
    x = np.linspace(0, 2*np.pi, 10)         # 建立 sin 的 x 值 
    y = np.sin(2 * np.pi * (x - 0.01 * i))  # 建立 sin 的 y 值  
    line.set_data(x, y)                     # 绘制 line 物件
    return line,

# 建立动画需要的 Figure 对象
fig = plt.figure()   
# 建立轴对象与设定大小
ax = plt.axes(xlim=(0, 2*np.pi), ylim=(-2, 2))    
# 最初化线条 line, 变量, 须留意变量 line 右边的逗号','是必须的  
line, = ax.plot([], [], lw=3, color='g')  
# interval = 20, 相当于每隔 20 毫秒执行 animate()动画  
anim = FuncAnimation(fig, animate,
                     frames = 200,          
                     init_func = init,                        
                     interval = 20)         # interval是控制速度
plt.show()








