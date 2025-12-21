# ch2_13_1.py
import matplotlib.pyplot as plt

d1 = [1, 2, 3, 4, 5, 6, 7, 8]           # data1线条之y值
d2 = [1, 3, 6, 10, 15, 21, 28, 36]      # data2线条之y值
d3 = [1, 4, 9, 16, 25, 36, 49, 64]      # data3线条之y值
d4 = [1, 7, 15, 26, 40, 57, 77, 100]    # data4线条之y值

plt.plot(d1, linestyle = 'solid')       # 预设实线
plt.plot(d2, linestyle = 'dotted')      # 虚点样式
plt.plot(d3, ls = 'dashed')             # 虚线样式
plt.plot(d4, ls = 'dashdot')            # 虚线点样式
plt.show()



