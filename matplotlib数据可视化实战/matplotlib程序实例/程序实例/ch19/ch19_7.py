# ch19_7.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
x = np.arange(14)
y = np.sin(x/3)
fig, ax = plt.subplots()
ax.set_title('plot() - drawstyle参数的使用')
# 绘制阶梯图 
ax.plot(x,y+2,drawstyle='steps')
ax.plot(x,y+1,drawstyle='steps-mid')
ax.plot(x,y,drawstyle='steps-post')
# 绘制直线图
ax.plot(x,y+2,'D--',color='m',alpha=0.3)
ax.plot(x,y+1,'D--',color='m',alpha=0.3)
ax.plot(x,y,'D--',color='m',alpha=0.3)
labels = ['steps','steps-mid','steps-post']
ax.legend(title='参数 drawstyle', labels=labels)
plt.show()



      
