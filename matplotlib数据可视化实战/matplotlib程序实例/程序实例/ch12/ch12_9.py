# ch12_9.py
import matplotlib.pyplot as plt
import matplotlib.image as img

macau = img.imread('macau.jpg')             # 读取原始图像
plt.figure()
for i in range(1,5):
    plt.subplot(2,2,i)
    x = 1 - 0.2*(i-1)                       # 调整色彩明暗参数
    plt.axis('off')                         # 关闭显示轴刻度
    plt.title(f'x = {x:2.1f}',color='b')    # 蓝色浮动值标题    
    src = macau * x                         # 处理像素值
    intmacau = src.astype(int)              # 将元素值转成整数
    plt.imshow(intmacau)                    # 显示图像
plt.show()



