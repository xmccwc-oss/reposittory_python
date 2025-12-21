import matplotlib.pyplot as plt
import matplotlib.image as img
import numpy as np

plt.rcParams['font.family'] = ['Microsoft JhengHei']
plt.rcParams['axes.unicode_minus'] = False

"""
plt.figure(num=None,figsize=None,dip=None,facecolor=None,edgcolor=None,
            frameon=True,FigureClass=<class 'matplot.figure.Figure'>,clear=False,**kwargs)
            
上述函数可以回传Figure对象，这个对象就是一个新的窗口图表，有了这个对象，未来可以调用OOAPI执行图表操作，函数内各参数意义如下：

num：如果是数字，则是图表编号；如果是字符串，则是图表名称。

figsize：这是选项，也可用rcParams["figure.figsize"]，这是图表的宽和高，单位是英寸，默认是[6.4,4.8]。

dpi：这是选项，也可用rcParams["figure.dpi"]，这是图表分辨率，单位是每英寸多少点，默认是100。

facecolor：这是选项，也可用rcParams["figure.facecolor"]，这是图表背景颜色，默认是白色。

edgecolor：这是选项，马可用rcParams["figure.edgecolor"]，这是图表边框颜色，默认是白色(white)。

frameon：这是布尔值选项，默认是True，如果是False，则不显示边框。

FigureClass：自定义图表。

clear：这是选项，默认是False。如果是True，则将此图表清除。

**kwargs：这是选项，可以设定更多Figure相关参数。

如果没有使用figure()函数，默认就是建立一个图表（Figure对象）或窗口，matplotlib模块官方网站用下列英文解说Figure。

The top level container for all the plot elements.
"""


def ch6_1():
    plt.figure(figsize=(7, 2))
    my_kwargs = dict(ha='center', va='center', fontsize=50, color='b')
    plt.text(0.5, 0.5, '明志科技大学', **my_kwargs)

    plt.savefig('ch6_1.png', dpi=300)
    plt.show()


def ch6_2():
    plt.figure(figsize=(7, 2), facecolor='yellow')
    my_kwargs = dict(ha='center', va='center', fontsize=50, color='b')
    plt.text(0.5, 0.5, "明志科技大学", **my_kwargs)

    plt.savefig('ch6_2.png', dpi=300)
    plt.show()


def ch6_3():
    data1 = [1, 2, 3, 4, 5, 6, 7, 8]
    data2 = [x ** 2 for x in data1]
    seq = [1, 2, 3, 4, 5, 6, 7, 8]

    plt.figure(1)
    plt.plot(seq, data1, '-*')
    plt.title("Test Chart 1", fontsize=24)
    plt.figure(2)
    plt.plot(seq, data2, '-o')
    plt.title("Test Chart 2", fontsize=24)
    plt.xlabel("x-Value", fontsize=14)
    plt.ylabel("y-Value", fontsize=14)

    plt.savefig('ch6_3.png', dpi=300)
    plt.show()


def ch6_4():
    plt.figure(1)
    pict = img.imread('jk.jpg')
    plt.axis('off')
    plt.title('洪锦魁', fontsize=24)
    plt.imshow(pict)

    plt.figure(2)
    pict = img.imread('macau.jpg')
    plt.axis('off')
    plt.title('澳门', fontsize=24)
    plt.imshow(pict)

    plt.savefig('ch6_4.png', dpi=300)
    plt.show()


def ch6_5():
    # 建立衰减数列
    x1 = np.linspace(0.0, 5.0, 50)
    y1 = np.cos(3 * np.pi * x1) * np.exp(-x1)
    # 建立非衰减数列
    x2 = np.linspace(0.0, 2.0, 50)
    y2 = np.cos(3 * np.pi * x2)

    plt.subplot(2, 1, 1)
    plt.title('衰减数列')
    plt.plot(x1, y1, 'go-')
    plt.ylabel('衰减值')

    plt.subplot(2, 1, 2)
    plt.plot(x2, y2, 'm.-')
    plt.xlabel('时间（秒）')
    plt.ylabel('非衰减值')

    plt.savefig('ch6_5.png', dpi=300)
    plt.show()


def ch6_6():
    data1 = [1, 2, 3, 4, 5, 6, 7, 8]
    data2 = [x ** 2 for x in data1]
    seq = [1, 2, 3, 4, 5, 6, 7, 8]
    plt.subplot(1, 2, 1)
    plt.plot(seq, data1, 'r-*')
    plt.subplot(1, 2, 2)
    plt.plot(seq, data2, 'm-o')

    plt.savefig('ch6_6.png', dpi=300)
    plt.show()


def ch6_7():
    def f(t):
        return np.exp(-t) * np.sin(2 * np.pi * t)

    x = np.linspace(0.0, np.pi, 100)
    plt.subplot(2, 2, 1)
    plt.plot(x, f(x))
    plt.title('子图1')

    plt.subplot(2, 2, 2)
    plt.plot(x, f(x))
    plt.title('子图2')

    plt.subplot(2, 2, 3)
    plt.plot(x, f(x))
    plt.title('子图3')

    plt.savefig('ch6_7.png', dpi=300)
    plt.show()


def ch6_7_1():
    def f(t):
        return np.exp(-t) * np.sin(2 * np.pi * t)

    x = np.linspace(0.0, np.pi, 100)
    plt.subplot(221)
    plt.plot(x, f(x))
    plt.title('子图1')

    plt.subplot(222)
    plt.plot(x, f(x))
    plt.title('子图2')

    plt.subplot(223)
    plt.plot(x, f(x))
    plt.title('子图3')

    plt.savefig('ch6_7_1.png', dpi=300)
    plt.show()


def ch6_8():
    def f(t):
        return np.exp(-t) * np.sin(2 * np.pi * t)

    x = np.linspace(0.0, np.pi, 100)
    plt.subplot(2, 2, 1)
    plt.plot(x, f(x))
    plt.title('子图1')

    plt.subplot(2, 2, 2)
    plt.plot(x, f(x))
    plt.title('子图2')

    plt.subplot(2, 1, 2)
    plt.plot(x, f(x))
    plt.title('子图3')

    plt.savefig('ch6_8.png', dpi=300)
    plt.show()


def ch6_9():
    plt.subplot(1, 2, 1)
    plt.text(0.15, 0.5, 'subplot(1,2,1)', fontsize=16, color='b')

    plt.subplot(2, 2, 2)
    plt.text(0.15, 0.5, 'subplot(2,2,2)', fontsize=16, color='m')

    plt.subplot(2, 2, 4)
    plt.text(0.15, 0.5, 'subplot(2,2,4)', fontsize=16, color='g')

    plt.savefig('ch6_9.png', dpi=300)
    plt.show()


def ch6_10():
    def f(t):
        return np.exp(-t) * np.sin(2 * np.pi * t)

    x = np.linspace(0.0, np.pi, 100)
    plt.subplot(2, 2, 1)
    plt.plot(x, f(x))
    plt.title('子图表1')

    plt.subplot(2, 2, 2)
    plt.plot(x, f(x))
    plt.title('子图表2')

    plt.subplot(2, 1, 2)
    plt.plot(x, f(x))
    plt.title('子图表3')

    plt.suptitle('主标题：衰减函数', fontsize=16, color='b')

    plt.savefig('ch6_10.png', dpi=300)
    plt.show()


def ch6_11():
    plt.figure()
    plt.subplot(projection='aitoff')
    plt.title('地理投影 = Aitoff', color='b')
    plt.grid(True)

    plt.figure()
    plt.subplot(projection='hammer')
    plt.title('地理投影 = Hammer', color='b')
    plt.grid(True)

    plt.figure()
    plt.subplot(projection='lambert')
    plt.title('地理投影 = Lambert', color='b')
    plt.grid(True)

    plt.figure()
    plt.subplot(projection='mollweide')
    plt.title('地理投影 = Mollweide', color='b')
    plt.grid(True)

    plt.savefig('ch6_11.png', dpi=300)
    plt.show()


def ch6_12():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y = np.sin(x ** 2)
    ax = plt.subplot()
    ax.plot(x, y)

    plt.savefig('ch6_12.png', dpi=300)
    plt.show()


def ch6_12_1():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    ax = plt.subplot()
    ax.plot(x, y1, lw=2)
    ax.plot(x, y2, linewidth=5)

    plt.savefig('ch6_12_1.png', dpi=300)
    plt.show()


def ch6_13():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y = np.sin(x ** 2)
    ax = plt.subplot()
    ax.plot(x, y)
    ax.set_title("sin function")
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    plt.savefig('ch6_13.png', dpi=300)
    plt.show()


def ch6_13_1():
    x = [x for x in range(9)]
    squares = [y * y for y in range(9)]
    ax = plt.subplot()
    ax.plot(squares)
    ax.set_aspect('equal')
    plt.savefig('ch6_13_1.png', dpi=300)
    plt.show()


def ch6_14():
    # 建立子图1
    x1 = np.linspace(0.0, 2 * np.pi, 300)
    ax1 = plt.subplot(211)
    ax1.plot(x1, np.sin(2 * np.pi * x1))

    # 建立子图2
    x2 = np.linspace(0.0, 3 * np.pi, 300)
    ax2 = plt.subplot(212)
    ax2.plot(x2, np.sin(4 * np.pi * x2))

    plt.savefig('ch6_14.png', dpi=300)
    plt.show()


def ch6_15():
    # 建立子图1
    x1 = np.linspace(0.0, 2 * np.pi, 300)
    ax1 = plt.subplot(211)
    ax1.plot(x1, np.sin(2 * np.pi * x1))

    # 建立子图2
    x2 = np.linspace(0.0, 3 * np.pi, 300)
    ax2 = plt.subplot(212, sharex=ax1)  # 将图表2的x轴与图表1的x轴共享
    ax2.plot(x2, np.sin(4 * np.pi * x2))

    plt.savefig('ch6_15.png', dpi=300)
    plt.show()


def ch6_16():
    """
   如果共享x轴，也可以取消显示上方子图的x轴标签
    """
    # 建立图表1
    x1 = np.linspace(0.0, 2 * np.pi, 300)
    ax1 = plt.subplot(211)
    ax1.plot(x1, np.sin(2 * np.pi * x1))
    ax1.tick_params(axis='x', labelbottom=False)  # 取消显示刻度标签
    # 建立图表2
    x2 = np.linspace(0.0, 3 * np.pi, 300)
    ax2 = plt.subplot(212, sharex=ax1)
    ax2.plot(x2, np.sin(4 * np.pi * x2))

    plt.savefig('ch6_16.png', dpi=300)
    plt.show()


def ch6_17():
    # 建立子图1
    x = np.linspace(0.0, 2 * np.pi, 300)
    ax1 = plt.subplot(121)
    ax1.plot(x, np.sin(x ** 2), 'b')

    # 建立子图2
    ax2 = plt.subplot(122)
    ax2.plot(x, 1 + np.sin(x ** 2), 'g--')

    plt.savefig('ch6_17.png', dpi=300)
    plt.show()


def ch6_18():
    # 建立子图1
    x = np.linspace(0.0, 2 * np.pi, 300)
    ax1 = plt.subplot(121)
    ax1.plot(x, np.sin(x ** 2), 'b')

    # 建立子图2
    ax2 = plt.subplot(122, sharey=ax1)  # 共享y轴
    ax2.plot(x, 1 + np.sin(x ** 2), 'g--')

    plt.savefig('ch6_18.png', dpi=300)
    plt.show()


def ch6_19():
    # 建立子图1
    x = np.linspace(0.0, 2 * np.pi, 300)
    ax1 = plt.subplot(121)
    ax1.plot(x, np.sin(x ** 2), 'b')

    # 建立子图2
    ax2 = plt.subplot(122, sharey=ax1)  # 共享y轴
    ax2.plot(x, 1 + np.sin(x ** 2), 'g--')
    ax2.tick_params(axis='y', labelleft=False)

    plt.suptitle('共享y轴')
    plt.savefig('ch6_19.png', dpi=300)
    plt.show()


def ch6_20():
    # 建立子图1
    x1 = np.linspace(0.0, 2 * np.pi, 300)
    ax1 = plt.subplot(221)
    ax1.plot(x1, np.sin(2 * np.pi * x1))
    ax1.tick_params(axis='x', labelbottom=False)

    # 建立子图2
    x2 = np.linspace(0.0, 3 * np.pi, 300)
    ax2 = plt.subplot(222, sharex=ax1, sharey=ax1)  # 共享x轴和y轴
    ax2.plot(x2, np.sin(4 * np.pi * x2))
    ax2.tick_params(axis='both', labelleft=False, labelbottom=False)

    # 建立子图3
    x3 = np.linspace(0, 2 * np.pi, 300)
    ax3 = plt.subplot(223, sharex=ax1, sharey=ax1)  # 共享x轴和y轴
    ax3.plot(x3, np.sin(x3 ** 2), 'b')

    # 建立子图4
    ax4 = plt.subplot(224, sharex=ax1, sharey=ax1)
    ax4.plot(x3, 1 + np.sin(x3 ** 2), 'g--')
    ax4.tick_params(axis='y', labelleft=False)
    plt.suptitle('共享x轴和y轴')
    plt.savefig('ch6_20.png', dpi=300)
    plt.show()


def ch6_22():
    """
    多子图的布局tight_layout()函数
    :return:
    """
    plt.rcParams['figure.facecolor'] = "Lightyellow"
    fsize = 24
    ax = plt.subplot()
    ax.plot([1, 3])
    ax.set_xlabel('x坐标', fontsize=fsize)
    ax.set_ylabel('y坐标', fontsize=fsize)
    ax.set_title('数据布局', fontsize=fsize)

    plt.savefig('ch6_22.png', dpi=300)
    plt.show()


def ch6_23():
    plt.rcParams['figure.facecolor'] = "Lightyellow"
    fsize = 24
    ax = plt.subplot()
    ax.plot([1, 3])
    ax.set_xlabel('x坐标', fontsize=fsize)
    ax.set_ylabel('y坐标', fontsize=fsize)
    ax.set_title('数据布局', fontsize=fsize)
    plt.tight_layout()

    plt.savefig('ch6_23.png', dpi=300)
    plt.show()


def ch6_24():
    def my_plot(ax, size):
        ax.plot([1, 3])
        ax.set_xlabel('x 坐标', fontsize=size)
        ax.set_ylabel('y 坐标', fontsize=size)
        ax.set_title('数据布局', fontsize=size)

    plt.rcParams['figure.facecolor'] = "Lightyellow"
    fsize = 24
    ax1 = plt.subplot(2, 2, 1)
    my_plot(ax1, fsize)
    ax2 = plt.subplot(2, 2, 2)
    my_plot(ax2, fsize)
    ax3 = plt.subplot(2, 2, 3)
    my_plot(ax3, fsize)
    ax4 = plt.subplot(2, 2, 4)
    my_plot(ax4, fsize)
    plt.tight_layout()

    plt.savefig('ch6_24.png', dpi=300)
    plt.show()


def ch6_26():
    def my_plot(ax, size):
        ax.plot([1, 3])
        ax.set_xlabel('x 坐标', fontsize=size)
        ax.set_ylabel('y 坐标', fontsize=size)
        ax.set_title('数据布局', fontsize=size)

    plt.rcParams['figure.facecolor'] = "Lightyellow"
    fsize = 24
    ax1 = plt.subplot(2, 2, 1)
    my_plot(ax1, fsize)
    ax2 = plt.subplot(2, 2, 3)
    my_plot(ax2, fsize)
    ax3 = plt.subplot(1, 2, 2)
    my_plot(ax3, fsize)
    plt.tight_layout()

    plt.savefig('ch6_26.png', dpi=300)
    plt.show()


def ch6_26_1():
    def my_plot(ax, size):
        ax.plot([1, 3])
        ax.set_xlabel('x 坐标', fontsize=size)
        ax.set_ylabel('y 坐标', fontsize=size)
        ax.set_title('数据布局', fontsize=size)

    plt.rcParams['figure.facecolor'] = "Lightyellow"
    plt.rcParams['figure.autolayout'] = True
    fsize = 24
    ax1 = plt.subplot(2, 2, 1)
    my_plot(ax1, fsize)
    ax2 = plt.subplot(2, 2, 3)
    my_plot(ax2, fsize)
    ax3 = plt.subplot(1, 2, 2)
    my_plot(ax3, fsize)

    plt.savefig('ch6_26_1.png', dpi=300)
    plt.show()


def ch6_27():
    fig, ax = plt.subplots(nrows=1, ncols=2)
    x = np.linspace(0, 2 * np.pi, 300)
    y = np.sin(x ** 2)
    ax[0].plot(x, y, 'b')
    ax[1].plot(x, y, 'g')

    plt.tight_layout()

    plt.savefig('ch6_27.png', dpi=300)
    plt.show()


def ch6_27_1():
    fig, ax = plt.subplots(1, 2)
    x = np.linspace(0, 2 * np.pi, 300)
    y = np.sin(x ** 2)
    ax[0].plot(x, y, 'b')
    ax[1].plot(x, y, 'g')

    plt.tight_layout()
    plt.savefig('ch6_27_1.png', dpi=300)
    plt.show()


def ch6_28():
    fig, ax = plt.subplots(2)
    x = np.linspace(0, 2 * np.pi, 300)
    y = np.sin(x ** 2)
    ax[0].plot(x, y, 'b')
    ax[1].plot(x, y, 'g')
    plt.tight_layout()
    plt.savefig('ch6_28.png', dpi=300)
    plt.show()


def ch6_29():
    fig, ax = plt.subplots(2, 2)
    x = np.linspace(0, 2 * np.pi, 300)
    y = np.sin(x ** 2)
    ax[0, 0].plot(x, y, 'b')
    ax[0, 0].set_title('子图[0,0]')
    ax[0, 1].plot(x, y, 'g')
    ax[0, 1].set_title('子图[0,1]')
    ax[1, 0].plot(x, y, 'm')
    ax[1, 0].set_title('子图[1,0]')
    ax[1, 1].plot(x, y, 'r')
    ax[1, 1].set_title('子图[1,1]')

    plt.tight_layout()

    plt.savefig('ch6_29.png', dpi=300)
    plt.show()


def ch6_30():
    fig, ax = plt.subplots(2, 2)
    x = np.linspace(0, 2 * np.pi, 300)
    y = np.sin(x ** 2)
    ax[0, 0].plot(x, y, 'b')
    ax[0, 0].set_title('子图[0,0]')
    ax[0, 1].plot(x, y, 'g')
    ax[0, 1].set_title('子图[0,1]')
    ax[1, 0].plot(x, y, 'm')
    ax[1, 0].set_title('子图[1,0]')
    ax[1, 1].plot(x, y, 'r')
    ax[1, 1].set_title('子图[1,1]')

    for a in ax.flat:
        a.set(xlabel='x 轴数据', ylabel='y 轴数据')

    plt.tight_layout()
    plt.savefig('ch6_30.png', dpi=300)
    plt.show()


def ch6_31():
    fig, ax = plt.subplots(2, 2)
    x = np.linspace(0, 2 * np.pi, 300)
    y = np.sin(x ** 2)
    ax[0, 0].plot(x, y, 'b')
    ax[0, 0].set_title('子图[0,0]')
    ax[0, 1].plot(x, y, 'g')
    ax[0, 1].set_title('子图[0,1]')
    ax[1, 0].plot(x, y, 'm')
    ax[1, 0].set_title('子图[1,0]')
    ax[1, 1].plot(x, y, 'r')
    ax[1, 1].set_title('子图[1,1]')

    for a in ax.flat:
        a.set(xlabel='x 轴数据', ylabel='y 轴数据')
    # 隐藏内侧的刻度标记和标签
    for a in ax.flat:
        a.label_outer()

    plt.tight_layout()
    plt.savefig('ch6_31.png', dpi=300)
    plt.show()


def ch6_32():
    x = np.linspace(0, 2 * np.pi, 300)
    y = np.sin(x ** 2)
    fig, ax = plt.subplots(3, sharex=True, sharey=True)
    fig.suptitle('共享x轴和y轴', fontsize=18)
    ax[0].plot(x, y ** 2, 'b--')
    ax[1].plot(x, 0.5 * y, 'go')
    ax[2].plot(x, y, 'm+')

    plt.savefig('ch6_32.png', dpi=300)
    plt.show()


def ch6_33():
    ax = plt.subplot(projection='polar')
    r = np.arange(0, 1, 0.001)
    theta = 2 * 2 * np.pi * r
    ax.plot(theta, r, 'm', lw=3)
    plt.title('极坐标图表', fontsize=16)
    plt.tight_layout()

    plt.savefig('ch6_33.png', dpi=300)
    plt.show()


def ch6_34():
    x = np.linspace(0, 2 * np.pi, 300)
    y = np.sin(x)
    fig, (ax1, ax2) = plt.subplots(1, 2, subplot_kw=dict(projection='polar'))
    ax1.plot(x, y)
    ax1.set_title('极坐标  sin 图', fontsize=12)
    ax2.plot(x, y ** 2)
    ax2.set_title('极坐标 sin 平方图', fontsize=12)

    plt.tight_layout()
    plt.savefig('ch6_34.png', dpi=300)
    plt.show()


def ch6_35():
    plt.rcParams['figure.facecolor'] = "lightyellow"
    fig = plt.figure()
    x = np.arange(1, 11)
    ax1 = fig.add_subplot(2, 2, 1)
    ax1.plot(x, x)
    ax1.set_title('子图221')

    ax1 = fig.add_subplot(2, 2, 3)
    ax1.plot(x, x, 'g')
    ax1.set_title('子图223')

    ax1 = fig.add_subplot(1, 2, 2)
    ax1.plot(x, x, 'm')
    ax1.set_title('子图122')

    plt.tight_layout()
    plt.savefig('ch6_35.png', dpi=300)
    plt.show()


def ch6_36():
    fig = plt.figure()
    gs = fig.add_gridspec(2)
    ax1 = fig.add_subplot(gs[0, 0])
    ax2 = fig.add_subplot(gs[1, 0])

    plt.savefig('ch6_36.png', dpi=300)
    plt.show()


def ch6_37():
    fig = plt.figure()
    gs = fig.add_gridspec(2, 2)
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_title('gs[0,0]')

    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_title('gs[0,1]')

    ax3 = fig.add_subplot(gs[1, 0])
    ax3.set_title('gs[1,0]')

    ax4 = fig.add_subplot(gs[1, 1])
    ax4.set_title('gs[1,1]')

    plt.tight_layout()

    plt.savefig('ch6_37.png', dpi=300)
    plt.show()


def ch6_38():
    fig = plt.figure()
    gs = fig.add_gridspec(2, 2)
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_title('gs[0,0]')

    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_title('gs[0,1]')

    ax3 = fig.add_subplot(gs[1, :])
    ax3.set_title('gs[1,:]')

    plt.tight_layout()
    plt.savefig('ch6_38.png', dpi=300)
    plt.show()


def ch6_39():
    x = np.linspace(0, 2 * np.pi, 300)
    y = np.sin(x ** 2)
    fig = plt.figure()
    gs = fig.add_gridspec(3, hspace=0)
    ax = gs.subplots(sharex=True, sharey=True)
    fig.suptitle('共享x轴和y轴', fontsize=18)
    ax[0].plot(x, y ** 2, 'b--')
    ax[1].plot(x, 0.5 * y, 'go')
    ax[2].plot(x, y, 'm+')

    for a in ax.flat:
        a.label_outer()

    plt.tight_layout()
    plt.savefig('ch6_39.png', dpi=300)
    plt.show()


def ch6_40():
    """
    建立2 X 2 的网格与共享x轴和y轴
    :return:
    """
    x = np.linspace(0, 2 * np.pi, 300)
    y = np.sin(x ** 2)
    fig = plt.figure()
    gs = fig.add_gridspec(2, 2, wspace=0)
    (ax1, ax2), (ax3, ax4) = gs.subplots(sharex='col', sharey='row')
    fig.suptitle('共享x(column)轴和y(row)轴', fontsize=18)
    ax1.plot(x, y, 'b')
    ax2.plot(x, y ** 2, 'g')
    ax3.plot(x + 1, y, 'm')
    ax4.plot(x + 2, y ** 2, 'r')

    plt.savefig('ch6_40.png', dpi=300)
    plt.show()


def ch6_41():
    fig, ax = plt.subplots(1, 1)
    x = np.linspace(0, 2 * np.pi, 300)
    y1 = np.sin(x)
    y2 = np.cos(x)
    ax.plot(x, y1)
    ax.plot(x, y2, 'g', lw='3')

    plt.savefig('ch6_41.png', dpi=300)
    plt.show()


def ch6_42():
    fig, ax1 = plt.subplots(1, 1)
    ax2 = ax1.twinx()  # 使用相同的x轴
    x = np.linspace(0, 2 * np.pi, 300)
    y1 = np.sin(x)
    y2 = np.cos(x) + 1
    ax1.plot(x, y1)
    ax2.plot(x, y2, 'g', lw='3')
    ax2.tick_params(axis='y', labelleft=False, colors='g')
    plt.savefig('ch6_42.png', dpi=300)

    plt.savefig('ch6_42.png', dpi=300)
    plt.show()


def ch6_43():
    fig = plt.figure()
    gs = fig.add_gridspec(2, 2)
    x = np.linspace(0, 2 * np.pi, 300)
    y = np.sin(x ** 2)
    gs_ax1 = fig.add_subplot(gs[0, 0])
    gs_ax1.plot(x, y, 'b')
    gs_ax1.set_title('子图[0,0]')

    gs_ax2 = fig.add_subplot(gs[0, 1])
    gs_ax2.plot(x, y, 'g')
    gs_ax2.set_title('子图[0,1]')

    gs_ax3 = fig.add_subplot(gs[1, 0])
    gs_ax3.plot(x, y, 'm')
    gs_ax3.set_title('子图[1,0]')

    gs_ax4 = fig.add_subplot(gs[1, 1])
    gs_ax4.plot(x, y, 'r')
    gs_ax4.set_title('子图[1,1]')

    plt.tight_layout()
    plt.savefig('ch6_43.png', dpi=300)
    plt.show()

def ch6_44():
    plt.rcParams['figure.facecolor'] = 'lightyellow'
    fig = plt.figure()
    gs = fig.add_gridspec(3, 3)
    x=np.arange(1,11)
    gs_ax1=fig.add_subplot(gs[0,:])   #使用切片模式
    gs_ax1.plot(x,x)
    gs_ax1.set_title('gs[0,:]')

    gs_ax2=fig.add_subplot(gs[1,:-1])  #使用切片模式
    gs_ax2.plot(x,x)
    gs_ax2.set_title('gs[1,:-1]')

    gs_ax3=fig.add_subplot(gs[1:,-1])   #使用切片模式
    gs_ax3.plot(x,x)
    gs_ax3.set_title('gs[1:,-1]')

    gs_ax4=fig.add_subplot(gs[-1,0])   #使用切片模式
    gs_ax4.plot(x,x)
    gs_ax4.set_title('gs[-1,0]')

    gs_ax5=fig.add_subplot(gs[-1,-2])
    gs_ax5.plot(x,x)
    gs_ax5.set_title('gs[-1,-2]')

    plt.tight_layout()
    plt.savefig('ch6_44.png', dpi=300)
    plt.show()

def ch6_45():
    plt.rcParams['figure.facecolor'] = 'lightyellow'
    fig=plt.figure()
    # 子图0行和1行的高度比是2:1
    # 子图0行和1行的宽度比是2:1
    gs=fig.add_gridspec(nrows=2,ncols=2,height_ratios=[2,1],
                        width_ratios=[2,1])
    # 建立子图对象
    ax1=fig.add_subplot(gs[0,0])
    ax2=fig.add_subplot(gs[0,1])
    ax3=fig.add_subplot(gs[1,:])

    # x轴数据
    x=np.linspace(0,2*np.pi,500)
    # 绘制子图
    ax1.plot(x,np.sin(x))
    ax2.plot(x,np.sin(x)**2,'g')
    ax3.plot(x,np.sin(x)+np.cos(x),'m')

    # 建立轴坐标签
    ax1.set_ylabel("y")
    ax3.set_xlabel("x")
    ax3.set_ylabel("y")

    plt.tight_layout()

    plt.savefig('ch6_45.png', dpi=300)
    plt.show()

def ch6_46():
    fig=plt.figure()
    ax=plt.axes([0.1,0.1,0.8,0.8])

    plt.savefig('ch6_46.png', dpi=300)
    plt.show()

def ch6_47():
    fig = plt.figure()
    ax = plt.axes([0.1,0.1,0.5,0.8])

    plt.savefig('ch6_47.png', dpi=300)
    plt.show()

def ch6_48():
    fig = plt.figure()
    ax = plt.axes([0.1,0.1,0.8,0.8])
    x=np.linspace(0,2*np.pi,500)
    ax.plot(x,np.sin(x)**2,'g')
    plt.savefig('ch6_48.png', dpi=300)
    plt.show()


def ch6_49():
    plt.rcParams['figure.facecolor'] = 'lightyellow'
    fig = plt.figure()
    x=np.arange(1,11)
    plt.plot(x,x)
    plt.title('外图表')

    # 新增子区域位置和大小
    left,bottom,right,top = 0.2,0.6,0.2,0.2
    # 设定子坐标对象
    ax2=fig.add_axes([left,bottom,right,top])
    ax2.plot(x,x,'g')
    ax2.set_title('内图表')

    plt.savefig('ch6_49.png', dpi=300)
    plt.show()

def ch6_50():
    x=np.linspace(0,2*np.pi,500)
    y=np.sin(2*np.pi*x)+1
    fig = plt.figure()
    ax = plt.axes()
    # ax.set_xlim([1,5])
    # ax.set_ylim([-0.5,2.5])
    plt.plot(x,y)

    plt.savefig('ch6_50.png', dpi=300)
    plt.show()

def ch6_51():
    x=np.linspace(0,2*np.pi,500)
    y=np.sin(2*np.pi*x)+1
    fig = plt.figure()
    ax = plt.axes()
    ax.set_xlim([1,5])
    ax.set_ylim([-0.5,2.5])
    plt.plot(x,y)

    plt.savefig('ch6_51.png', dpi=300)
    plt.show()




if __name__ == '__main__':
    # ch6_1()
    # ch6_2()
    # ch6_3()
    # ch6_4()
    # ch6_5()
    # ch6_6()
    # ch6_7()
    # ch6_7_1()
    # ch6_8()
    # ch6_9()
    # ch6_10()
    # ch6_11()
    # ch6_12()
    # ch6_12_1()
    # ch6_13()
    # ch6_13_1()
    # ch6_14()
    # ch6_15()
    # ch6_16()
    # ch6_17()
    # ch6_18()
    # ch6_19()
    # ch6_20()
    # ch6_22()
    # ch6_23()
    # ch6_24()
    # ch6_26()
    # ch6_26_1()
    # ch6_27()
    # ch6_27_1()
    # ch6_28()
    # ch6_29()
    # ch6_30()
    # ch6_31()
    # ch6_32()
    # ch6_33()
    # ch6_34()
    # ch6_35()
    # ch6_36()
    # ch6_37()
    # ch6_38()
    # ch6_39()
    # ch6_40()
    # ch6_41()
    # ch6_42()
    # ch6_43()
    # ch6_44()
    # ch6_45()
    # ch6_46()
    # ch6_47()
    # ch6_48()
    # ch6_49()
    # ch6_50()
    ch6_51()




