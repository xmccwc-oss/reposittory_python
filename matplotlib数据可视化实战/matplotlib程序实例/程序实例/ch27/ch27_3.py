# ch27_3.py
import matplotlib.pyplot as plt

figure, axes = plt.subplots()           # 建立子图对象
circle = plt.Circle((0.5,0.5), 0.4, fill=False,
                    linewidth=3, edgecolor='m') # 绘制圆
axes.set_aspect('equal')                # 设定坐标单位长度相同
plt.gca().add_artist(circle)            # 将对象加入图表对象
plt.show()






