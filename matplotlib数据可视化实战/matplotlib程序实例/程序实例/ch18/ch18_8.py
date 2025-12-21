# ch18_8.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
days = [x for x in range(0, 7)]             # 一周时间    
suspected = [22, 25, 45, 58, 69, 82, 95]    # 疑似病例 
cured = [8, 12, 16, 25, 43, 56, 68]         # 康原病例
deaths = [2, 2, 6, 7, 10, 12, 13]           # 往生人数
colors = ['orange','green','red']
labels = ['疑似病例','康原病例','往生人数']
xlabels = ['星期一','星期二','星期三','星期四',
           '星期五','星期六','星期日']
# 建立堆栈折线图
plt.stackplot(days, suspected,cured,deaths,colors=colors,
              labels=labels,baseline ='weighted_wiggle') 
plt.legend(loc='lower left') 
plt.title('病例数据统计数据',fontsize=16,color='b')
plt.xlabel('一周时间',fontsize=12,color='b')
plt.ylabel('全部病例数',fontsize=12,color='b')
plt.xticks(days,xlabels)
plt.show()






  
      
