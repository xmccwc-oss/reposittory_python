# ch10_4.py
import matplotlib.pyplot as plt
import numpy as np

xpt = np.linspace(0, 5, 500)                    # 建立含500个元素的数组
ypt = 1 - 0.5*np.abs(xpt-2)                     # y数组的变化
lwidths = (1+xpt)**2                            # 宽度数组  
plt.scatter(xpt,ypt,s=lwidths,c=xpt,cmap='hsv') # hsv色彩映射图
plt.show()





