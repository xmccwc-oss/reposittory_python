# ch13_6.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
Benz = [3367, 4120, 5539]                       # Benz线条
BMW = [4000, 3590, 4423]                        # BMW线条
Lexus = [5200, 4930, 5350]                      # Lexus线条
year = ["2023年","2024年","2025年"]             # 年度  

barW = 0.35                                     # 直方图宽度
plt.bar(year,Benz,color="green",width=barW,label="Benz")
plt.bar(year,BMW,color="yellow",width=barW,
        bottom=np.array(Benz),label="BMW")
plt.bar(year,Lexus,color="red",width=barW,
        bottom=np.array(Benz)+np.array(BMW),label="Lexus")
plt.title("销售报表", fontsize=24, color='b')
plt.xlabel("年度", fontsize=14, color='b')
plt.ylabel("数量", fontsize=14, color='b')
plt.legend()
plt.show()



