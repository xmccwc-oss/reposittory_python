# ch15_16.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
area = ['大陆','东南亚','东北亚','美国','欧洲','澳纽']
people = [10000,12600,9600,7500,5100,4800]
fig, ax = plt.subplots()
ax.pie(people,labels=area,autopct="%1.2f%%")
ax.set_title('使用 ax.set() 函数',fontsize=16,color='b')
ax.set(aspect='equal')              # 圆饼图保持圆形
plt.show()



      
