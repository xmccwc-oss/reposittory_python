# ch10_7.py
import matplotlib.pyplot as plt
import numpy as np

num = 100
while True:
    x = np.random.random(100)           # 可以产生num个0.0至1.0之间的数字
    y = np.random.random(100)
    t = x                               # 色彩随x轴变化
    plt.scatter(x, y, s=100, c=t, cmap='brg')
    plt.show()
    yORn = input("是否继续 ?(y/n) ")    # 询问是否继续
    if yORn == 'n' or yORn == 'N':      # 输入n或N则程序结束
        break

    

