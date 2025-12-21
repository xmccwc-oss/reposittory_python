# ch2_25.py
import matplotlib.pyplot as plt
import matplotlib.image as img

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
pict = img.imread('jk.jpg')
h, w, c = pict.shape
print(f"图文件高度   = {h}")
print(f"图文件宽度   = {w}")
print(f"图文件通道数 = {c}")
plt.axis('off')
plt.title("洪锦魁",fontsize=24)
plt.imshow(pict)
plt.show()



