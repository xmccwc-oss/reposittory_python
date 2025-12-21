# ch16_10.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
np.random.seed(10) 
data = np.random.randn(500) 
labels = ['data']
median_line = dict(linestyle='--',
                   linewidth=2.5,
                   color='g')
plt.boxplot(data,labels=labels,vert=False,medianprops=median_line)
plt.title("设计水平箱线图的中位数线",fontsize=16,color='b')
plt.show()




      
