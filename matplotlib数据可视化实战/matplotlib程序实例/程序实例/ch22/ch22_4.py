# ch22_4.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
np.random.seed(10)
# 建立 3 组随机数
data1 = np.random.randint(1, 100, size=100)     
data2 = np.random.randint(1, 100, size=100)     
data3 = np.random.randint(1, 100, size=100)
dataset = [data1, data2, data3]     # 3 组数据组成 dataset 
# 建立图表对象
fig = plt.figure()
ax = fig.gca()                      # 获得目前图表对象
vio = plt.violinplot(dataset)       # 建立小提琴图
for body in vio['bodies']:          # 小提琴图区块
    body.set_facecolor('cyan')      # 内部颜色是 cyan
    body.set_edgecolor('m')         # 边线颜色是 magenta
    body.set_alpha(0.8)             # 透明度 0.8
ax.set_title('3 组均匀分布的小提琴图',fontsize=16,color='b')
plt.show()



      
