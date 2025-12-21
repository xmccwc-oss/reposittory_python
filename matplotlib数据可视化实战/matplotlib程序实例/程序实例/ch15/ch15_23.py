# ch15_23.py
import matplotlib.pyplot as plt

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
plt.show()


