# ch15_13.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
area = ['大陆','东南亚','东北亚','美国','欧洲','澳纽']
people = [10000,12600,9600,7500,5100,4800]
plt.pie(people,labels=area,autopct="%1.2f%%",
        wedgeprops={'ec':'w','lw':5})
plt.title('使用 wedgeprops ec 和 lw',fontsize=16,color='b')
plt.show()



      
