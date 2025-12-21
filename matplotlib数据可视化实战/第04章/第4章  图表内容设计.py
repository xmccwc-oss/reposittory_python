import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.sans-serif'] = ['Microsoft JhengHei']
plt.rcParams['axes.unicode_minus'] = False


def ch4_1():
    """
    ===========在图表内建立线条
    1、在图表内建立水平线axhline()函数
    plt.axhline(y=0,xmin=0,xmax=1,**kwargs)
    alpha:
    y=0
    xmin=0|1 0:代表最左公位置，1：代表最右位置
    xmax=0|1,0:代表最左公位置，1：代表最右位置

    其他常用的**kwargs参数如下：
    color或c:颜色
    linestyle或ls:线条样式
    linewidth或lw:线条宽度
    zorder:当绘制多条线时，aorder值较小的先绘制。
    :return:
    """

    x = np.linspace(-2 * np.pi, 2 * np.pi, 100)
    y = 1 / (1 + np.exp(-x))

    plt.axhline(y=0, color='blue', linestyle='--')
    plt.axhline(y=0.5, color='red', linestyle=':')
    plt.axhline(y=1, color='green', linestyle='--')
    plt.plot(x, y, linewidth=2, color='gray', zorder=0)
    plt.xlim(-2 * np.pi, 2 * np.pi)

    plt.savefig('ch4_1.png', dpi=300)
    plt.show()


def ch4_2():
    """
    ===========在图表内建立线条
    1、在图表内建立水平线axhline()函数
    plt.axhline(y=0,xmin=0,xmax=1,**kwargs)
    alpha:
    y=0
    xmin=0|1 0:代表最左公位置，1：代表最右位置
    xmax=0|1,0:代表最左公位置，1：代表最右位置

    其他常用的**kwargs参数如下：
    color或c:颜色
    linestyle或ls:线条样式
    linewidth或lw:线条宽度
    zorder:当绘制多条线时，aorder值较小的先绘制。

    2、在图表内建立垂直线axvline()函数
    plt.axvline(x=0,ymin=0,ymax=1,**kwargs)
    x=0
    ymin=0~1 0:代表最下方位置，1：代表最上方位置
    其他常用的**kwargs
    alpha:
    color:
    linestyle或ls:线条样式
    linewidth或lw:线条宽度
    zorder:当绘制多条线时，zorder值较小的先绘制
    :return:
    """
    x = np.linspace(-2 * np.pi, 2 * np.pi, 100)
    y = 1 / (1 + np.exp(-x))
    plt.axhline(y=0, color='blue', linestyle='--')
    plt.axhline(y=0.5, color='red', linestyle=':')
    plt.axhline(y=1, color='green', linestyle='--')
    plt.axvline(color="gray", linestyle="-.", zorder=10)
    plt.plot(x, y, linewidth=2, color='gray', zorder=0)
    plt.xlim(-2 * np.pi, 2 * np.pi)

    plt.savefig('ch4_2.png', dpi=300)
    plt.show()


def ch4_3():
    """
    ===========在图表内建立线条
    1、在图表内建立水平线axhline()函数
    plt.axhline(y=0,xmin=0,xmax=1,**kwargs)
    alpha:
    y=0
    xmin=0|1 0:代表最左公位置，1：代表最右位置
    xmax=0|1,0:代表最左公位置，1：代表最右位置

    其他常用的**kwargs参数如下：
    color或c:颜色
    linestyle或ls:线条样式
    linewidth或lw:线条宽度
    zorder:当绘制多条线时，aorder值较小的先绘制。

    2、在图表内建立垂直线axvline()函数
    plt.axvline(x=0,ymin=0,ymax=1,**kwargs)
    x=0
    ymin=0~1 0:代表最下方位置，1：代表最上方位置
    其他常用的**kwargs
    alpha:
    color:
    linestyle或ls:线条样式
    linewidth或lw:线条宽度
    zorder:当绘制多条线时，zorder值较小的先绘制

    ==================================================
    3、在图表内绘制无限长的线条axline()函数
    plt.axline(xy1,xy2=None,slope=None,**kwargs)
    xy1,xy2：xy1是线条的一个点,xy2是线条的另一个点。如果省略xy2,则须使用slope参数。
    slope:斜率。

    其他常用的**kwargs参数如下：
    alpha:
    color或c:
    linestyle或ls:
    linewidth或lw:
    zorder:

    :return:
    """
    x = np.linspace(-2 * np.pi, 2 * np.pi, 100)
    y = 1 / (1 + np.exp(-x))
    plt.axhline(y=0, color='blue', linestyle='--', zorder=2)
    plt.axhline(y=0.5, color='red', linestyle=':', zorder=3)
    plt.axhline(y=1, color='green', linestyle='--', zorder=4)
    plt.axvline(color="gray", linestyle="-.", zorder=5)
    plt.axline((-2, 0), (2, 1), color='cyan', linewidth=3, zorder=6)
    plt.axline((-1, 0), slope=0.5, color='y', lw=2, zorder=7)
    plt.plot(x, y, linewidth=2, color='gray', zorder=1)
    plt.xlim(-2 * np.pi, 2 * np.pi)

    plt.savefig('ch4_3.png', dpi=300)
    plt.show()


def ch4_4():
    """
    axhspan()函数可以在坐标轴内增加水平参考区间，此函数语法如下：
    plt.axhspan(ymin,ymax,xmin=0,xmax=1,**kwargs)
    ymin:水平区间较低的y轴坐标
    ymax:水平区间较高的y轴坐标
    xmin:0~1，此数值是相对位置，水平区间x轴的较小位置。
    xmax:0~1,此数值是相对位置，水平区间x轴的较大位置。

    其他常用的**kwargs参数如下：
    alpha:
    color或c:
    edgecolor或ec:边界颜色。
    facecolor或fc:区间内部颜色。
    linestyle线条样式
    linewidth或lw:线条宽度
    zorder:当绘制多条线时，zorder值较小的先绘制。

    :return:
    """
    x = np.linspace(0.05, 2 * np.pi, 500)
    y = np.sin(x)
    plt.plot(x, y, lw=2, color='c', label="sin", zorder=8)
    plt.axhspan(ymin=0.0, ymax=0.5, fc='y', alpha=0.3, zorder=6)

    plt.savefig('ch4_4.png', dpi=300)
    plt.show()


def ch4_5():
    """
    axvspan()函数可以在坐标轴内增加垂直参考区间，此函数语法如下：
    plt.axvspan(xmin,xmax,ymin=0,ymax=1,**kwargs)
    xmin:垂直区间较左的x轴坐标
    xmax:垂直区间较右的x轴坐标
    ymin:0~1，此数值是相对位置，垂直区间y轴的较低位置。
    ymax:0~1,此数值是相对位置，垂直区间y轴的较高位置。

    其他常用的**kwargs参数如下：
    alpha:
    color或c:
    edgecolor或ec:边界颜色。
    facecolor或fc:区间内部颜色。
    linestyle线条样式
    linewidth或lw:线条宽度
    zorder:当绘制多条线时，zorder值较小的先绘制。

    :return:
    """
    x = np.linspace(0.05, 2 * np.pi, 500)
    y = np.sin(x)
    plt.plot(x, y, ls='-.', lw=2, color='c', label="sin", zorder=8)
    plt.axhspan(ymin=0.0, ymax=0.5, fc='y', alpha=0.3, zorder=6)
    plt.axvspan(xmin=0.5 * np.pi, xmax=1.5 * np.pi, fc='r', alpha=0.3, zorder=5)
    plt.legend()

    plt.savefig('ch4_5.png', dpi=300)
    plt.show()


def ch4_6():
    """填充区间fill()函数"""
    """
    plt.fill(*args,data=None,**kwargs)
    上述*args参数主要是一个x,y,[color]序列，x,y代表一个多边形端的x轴坐标和y轴坐标，color则是填充的色彩。
    plt.fill(x,y)
    plt.fill(x,y,'g')
    plt.fill(x1,y1,x2,y2)
    plt.fill(x1,y1,'g',x2,y2,'r')
    如果使用data参数，可以用下列方式 ：
    plt.fill('time','signal',data={'time':[0,1,2],'signal':[0,2,0]})
    其他常用**kwargs参数如下：
    color或c:颜色
    edgecolor或ec:边界颜色
    facecolor或fc:区间内部颜色
    fill:布尔值
    linestyle或ls:线条样式
    linewidth或lw:线条宽度
    zorder:当绘制多条线时，zorder值较小的先绘制
    """
    x = [0, 2, 4, 6]
    y = [0, 5, 6, 2]
    plt.fill(x, y, 'm')

    plt.savefig('ch4_6.png', dpi=300)
    plt.show()


def ch4_7():
    x = [0, 2, 4, 6]
    y = [0, 5, 6, 2]
    x2 = [7, 8, 9]
    y2 = [0, 3, 0]
    plt.fill(x, y, 'm', x2, y2, 'g')
    plt.savefig('ch4_7.png', dpi=300)
    plt.show()


def ch4_8():
    plt.fill('time', 'signal', 'g',
             data={'time': [0, 1, 2, 3], 'signal': [0, 1, 1, 0]})
    plt.xlabel('Time')
    plt.ylabel('Signal')

    plt.savefig('ch4_8.png', dpi=300)
    plt.show()


def ch4_9():
    x = np.arange(0.0, 3.0, 0.001)
    y = np.sin(2*np.pi * x)
    plt.plot(x, y)
    plt.fill(x, y, 'y', alpha=0.3)
    plt.axhline(0, color='k', lw=0.5)
    plt.xlabel('角度')
    plt.ylabel('sin波形值')
    plt.title('Sin波形')
    plt.savefig('ch4_9.png', dpi=300)
    plt.show()

def ch4_9_1():
    x=[3,6,3,0]
    y=[6,3,0,3]
    plt.fill(x,y)
    plt.savefig('ch4_9_1.png', dpi=300)
    plt.show()

def ch4_10():
    """填充区间fill_between()函数"""
    """
    plt.fill_between(x, y1, y2, where=None,**kwargs)
    上述参数意义如下：
    x:x轴区间
    y1,y2:上述会填满所有相对x轴数列y1和y2的区间。
    where:可以使用此设定排除一些水平区域
    如果不指定填满颜色，会使用默认的线条颜色填满，通常填满颜色会用较淡的颜色，所以可以设定alpha参数将颜色调淡
    其他常用的**kwargs参数如下：
    color:
    cmap:色彩映射的颜色地图，
    edgecolor:边界颜色
    facecolor:
    fill:布尔值
    linestyle:
    linewidth:
    zorder:
    
    """
    left=-np.pi
    right=np.pi
    x=np.linspace(left,right,100)
    y=np.sin(3*x)

    plt.plot(x,y)
    plt.fill_between(x,0,y,color='green',alpha=0.1)
    plt.savefig('ch4_10.png', dpi=300)
    plt.show()

def ch4_11():
    left=-np.pi
    right=np.pi
    x=np.linspace(left,right,100)
    y=np.sin(3*x)
    plt.plot(x,y)

    plt.fill_between(x,-1,y,color='yellow',alpha=0.3)
    plt.savefig('ch4_11.png', dpi=300)
    plt.show()

def ch4_12():
    a=-1
    b=2
    # 绘制区间图形
    x=np.linspace(-2,4,1000)
    y=a*x**2+b*x
    plt.plot(x,y,color='b')
    plt.fill_between(x,y1=y,y2=0,where=(x>=-2) &(x<=5),
                     facecolor='lightgreen')
    plt.grid()
    plt.savefig('ch4_12.png', dpi=300)
    plt.show()

def ch4_13():
    # 函数f(x)的系数
    a1=1
    c1=-2
    x=np.linspace(-2,3,1000)
    y1=a1*x**2+c1
    plt.plot(x,y1,color='b')

    a2=-1
    b2=2
    c2=2
    x=np.linspace(-2,3,1000)
    y2=a2*x**2+b2*x+c2
    plt.plot(x,y2,color='g')

    # 绘制区间
    plt.fill_between(x,y1=y1,y2=y2,where=(x>=-1) &(x<=2),
                     facecolor='yellow')
    plt.grid()
    plt.savefig('ch4_13.png', dpi=300)
    plt.show()

def ch4_14():
    x=np.arange(0,13.3,0.01)

    y1=17.5-2.5*x
    y2=8-0.6*x
    y3=np.minimum(y1,y2)    #取较低值

    plt.plot(x,y1,color='blue',label="17.5-2.5x")
    plt.plot(x,y2,color='green',label="8-0.6x")
    plt.ylim(0,10)
    plt.fill_between(x,0,y3,color='yellow')

    plt.legend()
    plt.savefig('ch4_14.png', dpi=300)
    plt.show()

def ch4_15():
    x=np.arange(0,13.3,0.01)
    y=3-x
    y1=17.5-2.5*x
    y2=8-0.6*x
    y3=np.minimum(y1,y2)    #取较低值

    plt.plot(x,y,color='r',label="3-x")
    plt.plot(x,y1,color='blue',label="17.5-2.5x")
    plt.plot(x,y2,color='green',label="8-0.6x")
    plt.ylim(0,10)
    plt.fill_between(x,y,y3,color='yellow')
    plt.legend()
    plt.savefig('ch4_15.png', dpi=300)
    plt.show()






if __name__ == '__main__':
    # ch4_1()
    # ch4_2()
    # ch4_3()
    # ch4_4()
    # ch4_5()
    # ch4_6()
    # ch4_7()
    # ch4_8()
    # ch4_9()
    # ch4_9_1()
    # ch4_10()
    # ch4_11()
    # ch4_12()
    # ch4_13()
    # ch4_14()
    ch4_15()

