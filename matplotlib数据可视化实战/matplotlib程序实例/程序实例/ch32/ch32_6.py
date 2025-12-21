# ch32_6.py
from matplotlib.animation import FuncAnimation  
import matplotlib.pyplot as plt  
import numpy as np  

# 建立最初化的 line 数据 (x, y) 
def init():  
    line.set_data([], [])  
    return line, 
# 建立逆时钟的螺纹线 
def animate(i):      
    r = 0.1 * i 
    x = r * np.sin(-r)      # 建立 x 点数据
    y = r * np.cos(-r)      # 建立 y 点数据      
    xlist.append(x)         # 将新的点数据 x 加入 xlist
    ylist.append(y)         # 将新的点数据 y 加入 ylist
    line.set_data(xlist, ylist)    # 更新线条     
    return line,
# 建立动画需要的 Figure 对象  
fig = plt.figure()
# 建立轴对象与设定大小
axes = plt.axes(xlim=(-25, 25), ylim=(-25, 25))  
# 最初化线条 line, 变量, 须留意变量 line 右边的逗号','是必须的  
line, = axes.plot([], [], lw=3, color='g')
# 最初化线条的 x, y 资料, xlist, ylist
xlist, ylist = [], []    
# interval = 20, 相当于每隔 20 毫秒执行 animate()动画     
anim = FuncAnimation(fig, animate,  
                     init_func = init,  
                     frames = 200, 
                     interval = 10)  
plt.show()


