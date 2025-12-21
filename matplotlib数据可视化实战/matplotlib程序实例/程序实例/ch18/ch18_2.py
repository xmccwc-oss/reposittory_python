# ch18_2.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
days = [1,2,3,4,5,6,7]              # 设定日期
working = [8,8,9,8,8,2,2]           # 设定每天工作时间
playing = [4,5,3,8,6,12,10]         # 设定每天玩手机的时间
eating = [2,2,3,2,3,4,4]            # 设定每天吃饭时间
sleeping = [10,9,9,6,7,6,8]          # 设定每天睡眠时间
labels = ['工作','玩手机','吃饭','睡眠']
xlabels = ['星期一','星期二','星期三','星期四',
           '星期五','星期六','星期日']
colors = ['orange','lightgreen','yellow','lightblue']
# 绘制堆栈折线图
plt.stackplot(days,working,playing,eating,sleeping,
              labels=labels,colors=colors)
plt.xlabel('日期',fontsize=12,color='b')
plt.ylabel('时数',fontsize=12,color='b')
plt.title('绘制一周时间分配图',fontsize=16,color='b')
plt.xticks(days,xlabels)
plt.legend()
plt.show()






  
      
