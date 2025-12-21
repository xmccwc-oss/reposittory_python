# ch15_11.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
area = ['大陆','东南亚','东北亚','美国','欧洲','澳纽']
people = [10000,12600,9600,7500,5100,4800]
patches = plt.pie(people,labels=area,autopct="%1.2f%%")
for edgecolor in patches[0]:
    edgecolor.set_edgecolor('w')        # 设定圆饼边界线是白色
plt.title('使用 set_edgecolor() 函数',fontsize=16,color='b')
plt.show()



      
