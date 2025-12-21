# ch15_19.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]    
lang = ["Python","C","Java","C++","PHP"]    # 程序语言标签
people = [350,200,250,150,270]              # 人数
labelgender = ['男生','女生']               # 性别标签
gender = [720,500]                          # 性别人数
colors = ['lightyellow','lightgreen']       # 自定性别色彩
data_no = [1,0,0,0]
# 建立外层程序语言圆饼图
plt.pie(people,pctdistance=0.8,labels=lang,autopct="%1.2f%%")
# 建立内层性别标签
plt.pie(gender,radius=0.6,labels=labelgender,colors=colors,
        autopct="%1.2f%%",labeldistance=0.45)
plt.pie(data_no,radius=0.2,colors='w')      # 建立最内层空的圆饼
plt.title("程序语言调查表",fontsize=16,color='b')
plt.show()



