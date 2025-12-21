# ch6_4.py
import matplotlib.pyplot as plt
import matplotlib.image as img

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
plt.figure(1)                       # 建立图表 1
pict = img.imread('jk.jpg')
plt.axis('off')
plt.title("洪锦魁",fontsize=24)
plt.imshow(pict)
plt.figure(2)                       # 建立图表 2
pict = img.imread('macau.jpg')
plt.axis('off')
plt.title("澳门",fontsize=24)
plt.imshow(pict)
plt.show()



