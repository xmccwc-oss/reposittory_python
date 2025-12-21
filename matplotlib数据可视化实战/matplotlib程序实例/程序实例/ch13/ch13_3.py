# ch13_3.py
import numpy as np
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
def dice_generator(num, sides):
    ''' 处理随机数 '''
    for i in range(num):              
        ranNum = np.random.randint(1, sides+1)    # 产生 1-6 随机数
        dice.append(ranNum)
def dice_count(sides):
    '''计算1-6个出现次数'''
    for i in range(1, sides+1):
        frequency = dice.count(i)           # 计算i出现在dice列表的次数
        times.append(frequency)          
num = 600                                   # 掷骰子次数
sides = 6                                   # 骰子有几面
dice = []                                   # 建立掷骰子的列表
times = []                                  # 储存每一面骰子出现次数列表
dice_generator(num, sides)                  # 产生掷骰子的列表
dice_count(sides)                           # 将骰子列表转成次数列表                          
x = np.arange(6)                            # 直方图x轴坐标
width = 0.35                                # 直方图宽度
plt.bar(x,times,width,color='orange',hatch='o')  # 绘制直方图
plt.ylabel('出现次数',color='b')
plt.title('测试 600次 ',fontsize=16,color='b')
plt.xticks(x, ('1', '2', '3', '4', '5', '6'), color='b')
plt.yticks(np.arange(0, 150, 15), color='b')
plt.show()


