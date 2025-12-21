# ch11_7.py
import matplotlib.pyplot as plt
import matplotlib as mpl

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
fig, ax = plt.subplots(figsize=(6, 1))
fig.subplots_adjust(bottom=0.5)             # 设定色彩条bottom的位置
norm = plt.Normalize(vmin=2, vmax=8)        # 定义色彩条的数值区间
fig.colorbar(mpl.cm.ScalarMappable(norm=norm, cmap='spring'),
             cax=ax, orientation='horizontal',
             label='自定义colorbar条')
plt.show()











