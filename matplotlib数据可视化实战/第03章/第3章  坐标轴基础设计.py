import numpy as np
import matplotlib.pyplot as plt

# from matplotlib数据可视化实战.matplotlib程序实例.程序实例.ch3.ch3_11 import the_labels

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False


def ch3_1():
    x = [x for x in range(9)]
    squares = [y * y for y in range(9)]

    plt.plot(squares)
    plt.axis([0, 9, 0, 70])
    plt.savefig('ch3_1.png')
    plt.show()


def ch3_2():
    x = [x for x in range(9)]
    squares = [y * y for y in range(9)]
    plt.plot(squares)
    xmin, xmax, ymin, ymax = plt.axis()
    print(f"xmin={xmin}")
    print(f"xmax={xmax}")
    print(f"ymin={ymin}")
    print(f"ymax={ymax}")

    plt.savefig('ch3_2.png')
    plt.show()


def ch3_2_1():
    x = [x for x in range(9)]
    squares = [y * y for y in range(9)]

    plt.plot(squares)
    plt.axis('equal')
    plt.savefig('ch3_2_1.png')
    plt.show()


def ch3_2_2():
    x = [x for x in range(9)]
    squares = [y * y for y in range(9)]
    plt.plot(squares)
    plt.axis('square')
    plt.savefig('ch3_2_2.png')
    plt.show()


def ch3_3():
    x = [x for x in range(9)]
    squares = [y * y for y in range(9)]
    plt.plot(squares)
    plt.xlim(0, 9)
    plt.ylim(0, 70)
    plt.savefig('ch3_3.png')
    plt.show()


def ch3_4():
    x = [x for x in range(9)]
    squares = [y * y for y in range(9)]
    plt.plot(squares)
    xmin, xmax = plt.xlim()
    ymin, ymax = plt.ylim()
    print(f"xmin = {xmin}")
    print(f"xmax = {xmax}")
    print(f"ymin = {ymin}")
    print(f"ymax = {ymax}")
    plt.savefig('ch3_4.png')
    plt.show()


def ch3_5():
    """
    Benz        3367        4120        5539
    BMW         4000        3590        4423
    Lexus       5200        4930        5350
    :return:
    """
    Benz = [3367, 4120, 5539]
    BMW = [4000, 3590, 4423]
    Lexus = [5200, 4930, 5350]

    seq = [2023, 2024, 2025]

    plt.plot(seq, Benz, '-*', seq, BMW, '-o', seq, Lexus, '-^')
    plt.title('销售报表', fontsize=24)
    plt.xlabel('年度', fontsize=14)
    plt.ylabel('数量', fontsize=14)

    plt.savefig('ch3_5.png')
    plt.show()


def ch3_6():
    """
    Benz        3367        4120        5539
    BMW         4000        3590        4423
    Lexus       5200        4930        5350
    :return:
    """
    Benz = [3367, 4120, 5539]
    BMW = [4000, 3590, 4423]
    Lexus = [5200, 4930, 5350]

    seq = [2023, 2024, 2025]
    labels = ['2023年', '2024年', '2025年']
    plt.xticks(seq, labels, fontsize=14)
    plt.plot(seq, Benz, '-*', seq, BMW, '-o', seq, Lexus, '-^')
    plt.title('销售报表', fontsize=24)
    plt.xlabel('年度', fontsize=14)
    plt.ylabel('数量', fontsize=14)

    plt.savefig('ch3_6.png')
    plt.show()


def ch3_7():
    """
    有时候，我们会绘制x轴间距的标记不均匀的图表，这时会造成坐标轴的标记重叠。
    :return:
    """
    x = [0.5, 1.0, 10, 50, 100]
    y = [5, 10, 35, 20, 25]
    labels = ['A', 'B', 'C', 'D', 'E']
    plt.xticks(x, labels, fontsize=14)
    plt.plot(x, y, '-o')
    plt.savefig('ch3_7.png')
    plt.show()


def ch3_8():
    """
    有时候，我们会绘制x轴间距的标记不均匀的图表，这时会造成坐标轴的标记重叠。
    :return:
    """
    x = [0.5, 1.0, 10, 50, 100]
    y = [5, 10, 35, 20, 25]
    labels = ['A', 'B', 'C', 'D', 'E']
    value = range(len(x))
    plt.xticks(value, x, fontsize=14)
    plt.plot(value, y, '-o')
    plt.savefig('ch3_8.png')
    plt.show()


def ch3_9():
    """旋转坐标轴标签"""
    week = [0, 1, 2, 3, 4, 5, 6]
    temperature = [23, 25, 29, 31, 26, 30, 24]
    labels = ['Sunday', 'Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
    plt.xticks(week, labels, fontsize=14, rotation=15)
    plt.plot(temperature, '-o')
    plt.title('一周的平均温度', fontsize=24)
    plt.xlabel('星期', fontsize=14)
    plt.ylabel('温度', fontsize=14)
    plt.savefig('ch3_9.png')
    plt.show()


def ch3_11():
    Benz = [3367, 4120, 5539]
    BMW = [4000, 3590, 4423]
    Lexus = [5200, 4930, 5350]
    seq = [2023, 2024, 2025]
    labels = ['2023年', '2024年', '2025年']
    plt.xticks(seq, labels, fontsize=14)
    plt.plot(seq, Benz, '-*', seq, BMW, '-o', seq, Lexus, '-^')
    plt.title('销售报表', fontsize=24)
    plt.xlabel('年度', fontsize=14)
    plt.ylabel('数量', fontsize=14)
    locs, the_labels = plt.xticks()
    print(f"locs       = {locs}")
    print(f"the_labels = {the_labels}")
    plt.savefig('ch3_11.png')
    plt.show()


def ch3_12():
    """更改刻度标签默认值"""
    x = np.linspace(0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.xticks(np.arange(0, 7, step=0.5))
    plt.plot(x, y1, c='c')
    plt.plot(x, y2, c='r')
    plt.savefig('ch3_12.png')
    plt.show()


def ch3_13():
    """使用yticks()函数执行y轴刻度标签设计"""
    x = np.linspace(0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.xticks(np.arange(0, 7, step=0.5))
    plt.yticks(np.arange(-1, 1.5, step=0.5))
    plt.plot(x, y1, c='c')
    plt.plot(x, y2, c='r')
    plt.savefig('ch3_13.png')
    plt.show()


def ch3_14():
    """
    使用xticks()函数和yticks()函数更改字号
    :return:
    """
    x = [0.5, 1.0, 10, 50, 100]
    y = [5, 10, 35, 20, 25]
    value = range(len(x))
    plt.xticks(value, x, fontsize=14)
    plt.plot(value, y, '-o')
    plt.savefig('ch3_14.png')
    plt.show()


def ch3_15():
    x = [0, 1, 2, 3, 4]
    y = [5, 10, 35, 20, 25]
    plt.rcParams['xtick.labelsize'] = 14
    plt.rcParams['ytick.labelsize'] = 16
    plt.plot(x, y, '-o')
    plt.savefig('ch3_15.png')
    plt.show()


def ch3_16():
    """
    刻度标签的颜色
    :return:
    """
    x = np.linspace(0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.xticks(np.arange(0, 7, step=0.5), color='b')
    plt.yticks(np.arange(-1, 1.5, step=0.5), color='g')
    plt.plot(x, y1, c='c')
    plt.plot(x, y2, c='r')
    plt.savefig('ch3_16.png')
    plt.show()


def ch3_17():
    x = np.linspace(0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.tick_params(axis='x', direction='in', color='b')
    plt.tick_params(axis='y', length=10, direction='inout', color='g')
    plt.plot(x, y1, c='c')
    plt.plot(x, y2, c='r')
    plt.savefig('ch3_17.png')
    plt.show()


def ch3_18():
    x = np.linspace(0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.tick_params(axis='both', length=10, direction='inout', color='r')
    plt.plot(x, y1, c='c')
    plt.plot(x, y2, c='r')
    plt.savefig('ch3_18.png')
    plt.show()

def ch3_19():
    """
    字体设定
    :return:
    """
    font1={'family':'Arial', 'color':'blue', 'weight':'bold', 'size':20}
    font2={'family':'Old English Text MT', 'color':'green', 'weight':'normal', 'size':12}
    x = np.linspace(0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, c='c')
    plt.plot(x, y2, c='r')
    plt.title('Sin and Cos function', fontdict=font1)
    plt.xlabel('x-value', fontdict=font2)
    plt.ylabel('y-value', fontdict=font2)
    plt.savefig('ch3_19.png')
    plt.show()

def ch3_20():
    """
    ------loc-----
    'best':1        'upper right':2         'lower left':3      'lower right':4         'right':5与'center rihgt'相同
    'center left':6 'center right':7        'lower center':8    'upper center':9        'center':10

    :return:
    """
    Benz=[3367,4120,5539]
    BMW=[4000,3590,4423]
    Lexus=[5200,4930,5350]

    seq=[2023,2024,2025]
    labels=['2023年','2024年','2025年']
    plt.xticks(seq,labels)
    plt.plot(seq,Benz,'-*',label='Benz')
    plt.plot(seq,BMW,'-o',label='BMW')
    plt.plot(seq,Lexus,'-^',label='Lexus')
    # plt.legend()
    # plt.legend(loc='best')     #等同上一语句
    # plt.legend(loc='upper right')
    # plt.legend(loc='center left')
    plt.legend(loc=6)    #等同上一语句
    plt.title('销售报表',fontsize=24)
    plt.xlabel('年度',fontsize=14)
    plt.ylabel('数量',fontsize=14)
    plt.savefig('ch3_20.png')
    plt.show()

def ch3_23():
    """
    设定图例边框与图例背景颜色
    :return:
    """
    Benz=[3367,4120,5539]
    BMW=[4000,3590,4423]
    Lexus=[5200,4930,5350]
    seq=[2023,2024,2025]
    labels=['2023年','2024年','2025年']
    plt.xticks(seq,labels)
    plt.plot(seq,Benz,'-*',label='Benz')
    plt.plot(seq,BMW,'-o',label='BMW')
    plt.plot(seq,Lexus,'-^',label='Lexus')
    # plt.legend(loc=6,edgecolor='b',facecolor='y')
    #图例的标记点数为3个
    # plt.legend(loc=7,edgecolor='b',facecolor='y',numpoints=3)
    # 取消图例边框
    # plt.legend(loc=6,edgecolor='b',facecolor='y',numpoints=3,frameon=False)
    # 设立图例阴影
    plt.legend(loc=6,edgecolor='b',facecolor='y',numpoints=3,frameon=True,shadow=True)


    plt.title('销售报表',fontsize=24)
    plt.xlabel('年度')
    plt.ylabel('数量')

    plt.savefig('ch3_23.png')
    plt.show()


def ch3_28():
    """
    设定图例边框与图例背景颜色
    :return:
    """
    Benz = [3367, 4120, 5539]
    BMW = [4000, 3590, 4423]
    Lexus = [5200, 4930, 5350]
    seq = [2023, 2024, 2025]
    labels = ['2023年', '2024年', '2025年']
    plt.xticks(seq, labels)
    plt.plot(seq, Benz, '-*', label='Benz')
    plt.plot(seq, BMW, '-o', label='BMW')
    plt.plot(seq, Lexus, '-^', label='Lexus')
    # plt.legend(loc=6,edgecolor='b',facecolor='y')
    # 图例的标记点数为3个
    # plt.legend(loc=7,edgecolor='b',facecolor='y',numpoints=3)
    # 取消图例边框
    # plt.legend(loc=6,edgecolor='b',facecolor='y',numpoints=3,frameon=False)
    # 设立图例阴影
    # 设定图例在图表的右上角
    plt.legend(loc=6, edgecolor='b', facecolor='y', numpoints=3, frameon=True, shadow=True)
    # plt.legend(bbox_to_anchor=(1, 1))
    plt.legend(bbox_to_anchor=(1, 1),title='汽车品牌')
    plt.tight_layout(pad=7)

    plt.title('销售报表', fontsize=24)
    plt.xlabel('年度')
    plt.ylabel('数量')
    plt.savefig('ch3_28.png')
    plt.show()

def ch3_29():
    """一个图表有两个图例"""
    x = np.linspace(0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    """
    回传值：plt.plot()
    sin_line,= plt.plot(x,y1,'r'),第一元素是线条对象，第二元素是绘图的子区间。
    """
    sin_line,=plt.plot(x,y1,label="sin",linestyle="--")
    cos_line,=plt.plot(x,y2,label="cos",linewidth=3)
    """
    回传值：plt.legend(),回传的是图例对象
    """
    sin_legend=plt.legend(handles=[sin_line],loc=1)
    # 得到当前的子图表（axes）plt.gca()
    plt.gca().add_artist(sin_legend)
    plt.legend(handles=[cos_line],loc=4)
    plt.savefig('ch3_29.png')
    plt.show()

def ch3_30():
    """综合应用"""
    x1 = np.linspace(-1.5,1.5, 31)
    y1 = np.cos(x1) ** 2
    # 移除y1>0.6的点
    x2=x1[y1<=0.6]
    y2=y1[y1<=0.6]

    # 屏蔽y1>0.7的点
    y3=np.ma.masked_where(y1>0.7,y1)

    # 将y1>0.8的点设为NaN
    y4=y1.copy()
    y4[y4>0.8]=np.nan

    plt.plot(x1*0.1,y1,'o-',label='正常显示')
    plt.plot(x2*0.4,y2,'o-',label='移除点')
    plt.plot(x1*0.7,y3,'o-',label='屏蔽点')
    plt.plot(x1*1.0,y4,'o-',label='将点设为NaN')

    plt.legend()
    plt.title('cos()函数显示与屏蔽点的应用')
    plt.savefig('ch3_30.png')
    plt.show()

def ch3_31():
    """
    plt.grid(visible=None,which='major',axis='both',**kwargs)

    :return:
    """
    x=np.linspace(0,2*np.pi,500)
    y1 = np.sin(x)
    y2 = np.cos(x)

    plt.plot(x,y1,label='sin')
    plt.plot(x,y2,label='cos')
    plt.legend()
    # plt.grid()
    # 显示垂直线
    # plt.grid(axis='x')
    # 显示水平线
    # plt.grid(axis='y')

    # 显示虚线的隔线
    plt.grid(c='y',linestyle='--',lw=1)

    plt.savefig('ch3_31.png')
    plt.show()




if __name__ == '__main__':
    # ch3_1()
    # ch3_2()
    # ch3_2_1()
    # ch3_2_2()
    # ch3_3()
    # ch3_4()
    # ch3_5()
    # ch3_6()
    # ch3_7()
    # ch3_8()
    # ch3_9()
    # ch3_11()
    # ch3_12()
    # ch3_13()
    # ch3_14()
    # ch3_15()
    # ch3_16()
    # ch3_17()
    # ch3_18()
    # ch3_19()
    # ch3_20()
    # ch3_23()
    # ch3_28()
    # ch3_29()
    # ch3_30()
    ch3_31()
