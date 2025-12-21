# ch5_1.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]                                
squares = [0, 1, 4, 9, 16, 25, 36, 49, 64]
plt.plot(squares)           
plt.axis([0, 8, 0, 70])     # 绘制线条
x = 2
y = 30
plt.plot(x, y, 'bo')        # 输出位智绘制蓝色的点
plt.text(x, y, '深智数字')  # 输出字符串
plt.grid()
plt.show()












