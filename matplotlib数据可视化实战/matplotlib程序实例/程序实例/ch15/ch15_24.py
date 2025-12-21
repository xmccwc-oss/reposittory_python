# ch15_24.py
import matplotlib.pyplot as plt
from matplotlib.patches import ConnectionPatch

plt.rcParams["font.family"] = ["Microsoft JhengHei"]  
fig = plt.figure()
ax1 = fig.add_subplot(121)
ax2 = fig.add_subplot(122)
fig.subplots_adjust()
# 定义程序语言人数 
lang = ['Python','C','Java', 'C++','PHP']
people = [350,200,250,150,270]
# 定义男女生人数
labelgender = ['男生', '女生']
gender = [720,500]
# 绘制程序语言人数圆饼图
ax1.pie(people,autopct='%1.1f%%',startangle=20,labels=lang)
ax1.set_title("程序语言使用调查表",color='b')
# 绘制男女生圆饼图
ax2.pie(gender,autopct='%1.1f%%',startangle=70,labels=labelgender,
        radius=0.7,colors=['lightgreen','yellow'])
ax2.set_title("男女生比例调查表",color='b')
# 建立上方线条
con_a = ConnectionPatch(xyA=(0,1), xyB=(0,0.7),
                        coordsA=ax1.transData,
                        coordsB=ax2.transData,
                        axesA=ax1, axesB=ax2
                       )
# 建立下方线条
con_b = ConnectionPatch(xyA=(0,-1), xyB=(0,-0.7),
                        coordsA=ax1.transData,
                        coordsB=ax2.transData,
                        axesA=ax1, axesB=ax2
                       )
# 线条连接
for con in [con_a, con_b]:
    ax2.add_artist(con)   
plt.show()


