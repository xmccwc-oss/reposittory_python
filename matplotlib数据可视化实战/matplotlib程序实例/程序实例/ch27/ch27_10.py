# ch27_10.py
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np

fig = plt.figure()  
ax = fig.add_subplot(111)
img = np.arange(25).reshape(5, 5)       # 建立影像 
ax.imshow(img, cmap='Blues')
ax.add_patch(Rectangle((0.5,0.5),       # 矩形 xy
                       3, 3,            # 宽与高
                       fc ='none',      # 内部颜色
                       ec = 'g',        # 矩形框的颜色
                       linestyle='--',  # 线条样式
                       lw = 8) )        # 矩形线宽
plt.show()






