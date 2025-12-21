# ch27_11.py
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import matplotlib.image as img

jk = img.imread('jk.jpg')               # 读取原始图像
fig, ax = plt.subplots()                # 建立 axes 轴对象
im = ax.imshow(jk)                      # 显示 jk 影像对象
ax.add_patch(Rectangle((60,30),         # 矩形 xy
                       200, 200,        # 宽与高
                       fc ='none',      # 内部颜色
                       ec = 'g',        # 矩形框的颜色
                       lw = 5) )        # 矩形线宽
ax.axis('off')                          # 关闭轴标记与刻度
plt.show()







