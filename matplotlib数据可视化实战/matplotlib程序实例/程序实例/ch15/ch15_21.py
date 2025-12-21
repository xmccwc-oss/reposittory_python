# ch15_21.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]    
product = ["家电","生活用品","图书","保健","彩妆"]  # 产品标签
revenue = [23000,18000,12000,15000,16000]           # 业绩
patches = plt.pie(revenue,labels=product,autopct="%1.2f%%")
plt.legend(patches[0],product,loc='center left',
           title="产品类别",
           bbox_to_anchor=(1,0,0.5,1))
plt.title("销售品项分析",fontsize=16,color='b')
plt.show()



