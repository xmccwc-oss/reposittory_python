# ch15_7.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
area = ['大陆','东南亚','东北亚','美国','欧洲','澳纽']
people = [10000,12600,9600,7500,5100,4800]
exp = [0.0,0.0,0.1,0.0,0.0,0.1]
colors = ['#ff9999','#66b4ff','#99ff88','#ffcc99','#00ffff','#ff00ff']
plt.pie(people,labels=area,explode=exp,autopct="%1.2f%%",
        colors=colors)
plt.title('五月份国外旅游调查表',fontsize=16,color='b')
plt.show()



      
