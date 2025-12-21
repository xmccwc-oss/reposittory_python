# ch27_5.py
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
import matplotlib.image as img

jk = img.imread('jk.jpg')               # 读取原始图像
fig, ax = plt.subplots()                # 建立 axes 轴对象
im = ax.imshow(jk)                      # 显示 jk 影像对象
# 建立剪辑模式
patch = Circle((160,160),radius=150,transform=ax.transData)
im.set_clip_path(patch)                 # 建立剪辑结果
ax.axis('off')                          # 关闭轴标记与刻度
plt.show()







