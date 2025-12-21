# ch15_10.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
area = ['大陆','东南亚','东北亚','美国','欧洲','澳纽']
people = [10000,12600,9600,7500,5100,4800]
exp = [0.0,0.0,0.1,0.0,0.0,0.1]
patches, texts, autotexts = plt.pie(people,labels=area,
        explode=exp,autopct="%1.2f%%")
for txt in texts:               # 设定标签
    txt.set_color('m')          # 色彩设定
    txt.set_size(14)            # 字号
for txt in autotexts:           # 设定百分比
    txt.set_color('w')          # 色彩设定
    txt.set_size(12)            # 字号
plt.title('五月份国外旅游调查表',fontsize=16,color='b')
plt.show()



      
