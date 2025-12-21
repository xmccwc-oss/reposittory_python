# ch13_10.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
Benz = [3367, 4120, 5539]                   # Benz线条
BMW = [4000, 3590, 4423]                    # BMW线条
Lexus = [5200, 4930, 5350]                  # Lexus线条
year = ["2023年","2024年","2025年"]         # 年度  

barH = 0.35                                 # 条形图高度
plt.barh(year,Benz,color="green",height=barH,label="Benz")
plt.barh(year,BMW,color="yellow",height=barH,
        left=np.array(Benz),label="BMW")
plt.barh(year,Lexus,color="red",height=barH,
        left=np.array(Benz)+np.array(BMW),label="Lexus")
plt.title("销售报表", fontsize=24, color='b')
plt.xlabel("数量", fontsize=12, color='b')
plt.ylabel("年度", fontsize=12, color='b')
plt.legend()
plt.show()



