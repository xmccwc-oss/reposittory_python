# ch18_1.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
days = [1,2,3,4,5,6,7]                  # 设定日期
working = [5,4,6,5,8,4,3]               # 设定每天工作时间
playing =  [2,5,3,4,5,8,6]              # 设定每天玩手机的时间
labels = ['工作','玩手机']
xlabels = ['星期一','星期二','星期三','星期四',
           '星期五','星期六','星期日']
# 绘制堆栈折线图
plt.stackplot(days,working,playing,labels=labels)
plt.xlabel('日期',fontsize=12,color='b')
plt.ylabel('时数',fontsize=12,color='b')
plt.title('绘制一周工作和玩手机的时间',fontsize=16,color='b')
plt.xticks(days,xlabels)
plt.legend(loc='upper left')
plt.show()






  
      
