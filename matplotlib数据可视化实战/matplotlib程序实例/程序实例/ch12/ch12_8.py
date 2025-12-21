# ch12_8.py
import matplotlib.pyplot as plt
import matplotlib.image as img

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
macau = img.imread('macau.jpg')     # 读取原始图像
plt.figure()

plt.subplot(221)        # 原始图像
plt.axis('off')
plt.title('原始图像')
plt.imshow(macau)

plt.subplot(222)
r = macau.copy()        # 复制图像
r[:,:,[1,2]] = 0        # 保留红色元素, 设定绿色和蓝色元素是 0
plt.axis('off')
plt.title('Red元素图像')
plt.imshow(r)

plt.subplot(223)
g = macau.copy()        # 复制图像
g[:,:,[0,2]] = 0        # 保留绿色元素, 设定红色和蓝色元素是 0
plt.axis('off')
plt.title('Green元素图像')
plt.imshow(g)

plt.subplot(224)
b = macau.copy()        # 复制图像
b[:,:,[0,1]] = 0        # 保留蓝色元素, 设定红色和绿色元素是 0
plt.axis('off')
plt.title('Blue元素图像')
plt.imshow(b)
plt.show()



