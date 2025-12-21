# ch16_15.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.rcParams["axes.unicode_minus"] = False
np.random.seed(10)
# 建立 3 组数据
data = [np.random.randn(1000) for x in range(1,4)]
labels = ['x1','x2','x3']
# 建立子图
fig, ax = plt.subplots(nrows=1,ncols=2,figsize=(9,5))
# 建立正常的箱形图盒子
box1 = ax[0].boxplot(data,
                     patch_artist=True, # 含颜色
                     labels=labels)     # x 轴标记
ax[0].set_title('预设箱线图盒子')
# 建立缺口箱线图盒子
box2 = ax[1].boxplot(data,
                     notch=True,        # 缺口
                     patch_artist=True, # 含颜色
                     labels=labels)     # x 轴标记
ax[1].set_title('缺口箱线图盒子')
# 箱线盒填上颜色
colors = ['lightgreen', 'yellow', 'aqua']
for box in (box1,box2):
    for patch, color in zip(box['boxes'], colors):
        patch.set_facecolor(color)
# 建立水平轴线
for ax in [ax[0], ax[1]]:
    ax.yaxis.grid(True)
    ax.set_xlabel('3 组数据')
    ax.set_ylabel('观察值')
plt.show()



      
