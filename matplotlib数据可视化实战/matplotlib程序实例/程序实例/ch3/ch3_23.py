# ch3_23.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
Benz = [3367, 4120, 5539]               # Benz线条
BMW = [4000, 3590, 4423]                # BMW线条
Lexus = [5200, 4930, 5350]              # Lexus线条

seq = [2023, 2024, 2025]                # 年度
labels = ["2023年","2024年","2025年"]
plt.xticks(seq,labels)
plt.plot(seq, Benz, '-*', label='Benz')
plt.plot(seq, BMW, '-o', label='BMW')
plt.plot(seq, Lexus, '-^', label='Lexus')
plt.legend(loc=6,edgecolor='b',facecolor='y')
plt.title("销售报表", fontsize=24)
plt.xlabel("年度", fontsize=14)
plt.ylabel("数量", fontsize=14)
plt.show()



