# ch32_7.py
from matplotlib.animation import FuncAnimation 
import matplotlib.pyplot as plt   

# 输出文字, 这个函数将被重复调用
def animate(i):
    label.set_text(string[:i + 1])      # 显示字符串

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
# 建立动画需要的 Figure 对象和轴对象
fig, ax = plt.subplots()
# 建立轴对象与设定大小
ax.set(xlim=(-1,1), ylim=(-1,1))
string = '我的梦幻大学 - 明志科技大学'  # 设定字符串
# 使用水平与垂直置中在坐标 0,0 位置显示字符串
label = ax.text(0,0,string[0],ha='center',va='center',
                fontsize=20, color="b")
# interval = 300, 相当于每隔 0.3 秒执行 animate()动画
anim = FuncAnimation(fig,animate,
                     frames=len(string),# 字符串长度当作frames数
                     interval=300)
ax.axis('off')
plt.show()




