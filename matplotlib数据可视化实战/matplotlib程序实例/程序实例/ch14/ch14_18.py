# ch14_18.py
import cv2
import matplotlib.pyplot as plt

src = cv2.imread("snow.jpg",cv2.IMREAD_GRAYSCALE)
plt.subplot(121)                    # 建立子图 1
plt.imshow(src, 'gray')             # 灰度显示第1张图
plt.subplot(122)                    # 建立子图 2
plt.hist(src.ravel(),256)           # 降维再绘制直方图
plt.tight_layout()
plt.show()




