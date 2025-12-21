# ch10_8.py
import matplotlib.pyplot as plt
import numpy as np

def loc(index):
    ''' 处理坐标的移动 '''
    x_mov = np.random.choice([-3, 3])       # 随机x轴移动值
    xloc = x[index-1] + x_mov               # 计算x轴新位置
    y_mov = np.random.choice([-5, -1, 1, 5])   # 随机y轴移动值
    yloc = y[index-1] + y_mov               # 计算y轴新位置
    x.append(xloc)                          # x轴新位置加入列表
    y.append(yloc)                          # y轴新位置加入列表
    
num = 10000                                 # 设定随机点的数量
x = [0]                                     # 设定第一次执行x坐标
y = [0]                                     # 设定第一次执行y坐标
while True:
    for i in range(1, num):                 # 建立点的坐标
        loc(i)
    t = x                                   # 色彩随x轴变化
    plt.scatter(x, y, s=2, c=t, cmap='brg')
    plt.axis('off')                         # 隐藏坐标
    plt.show()
    yORn = input("是否继续 ?(y/n) ")        # 询问是否继续
    if yORn == 'n' or yORn == 'N':          # 输入n或N则程序结束
        break
    else:
        x[0] = x[num-1]                     # 上次结束x坐标成新的起点x坐标
        y[0] = y[num-1]                     # 上次结束y坐标成新的起点y坐标
        del x[1:]                           # 删除旧列表x坐标元素
        del y[1:]                           # 删除旧列表y坐标元素





    

