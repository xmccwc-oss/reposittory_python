# ch14_5.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
np.random.seed(10)
sides = 6
# 建立 10000 个 1-6(含) 的整数随机数 
dice = np.random.randint(1,sides+1,size=10000)  # 建立随机数
# 设定 bins = sides = 6    
h = plt.hist(dice, sides)                       # 绘制hist图
print("骰子出现次数 : ",h[0])
plt.ylabel('次数')
plt.xlabel('骰子点数')
plt.title('测试 10000 次')
plt.show()

    





