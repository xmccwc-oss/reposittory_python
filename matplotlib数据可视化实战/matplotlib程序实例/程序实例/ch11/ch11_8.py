# ch11_8.py
import matplotlib.pyplot as plt
import matplotlib as mpl

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
fig, ax = plt.subplots(figsize=(6, 1))
fig.subplots_adjust(bottom=0.5)             # 设定色彩条bottom的位置
# 自行设计色彩映像图
mycmap = mpl.colors.ListedColormap(['r','g','b'])
# 建立色彩边界值
mynorm = mpl.colors.BoundaryNorm([2, 4, 6, 8], 3)                                   
fig.colorbar(mpl.cm.ScalarMappable(norm=mynorm, cmap=mycmap),
             cax=ax, orientation='horizontal',
             label='自定义colormap和colorbar')
plt.show()











