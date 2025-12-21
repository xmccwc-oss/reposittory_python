import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
import matplotlib.image as img


mpl.rcParams['font.sans-serif'] = ['SimHei']
mpl.rcParams['axes.unicode_minus'] = False


print(f"matplotlib version:{mpl.__version__}")


def ch2_1():
    x = np.arange(0, 9)
    squares = [i ** 2 for i in range(0, 9)]
    plt.plot(x, squares, color="#FF9947", linewidth=3, linestyle="-")
    plt.savefig("ch2_1.png")
    plt.show()


def ch2_2():
    x = [x for x in range(9)]
    squares = [i ** 2 for i in range(0, 9)]
    plt.plot(x, squares, color="#22FF28", linewidth=4, linestyle=":")
    plt.savefig("ch2_2.png")
    plt.show()


def ch2_3():
    x = [x for x in range(9)]
    squares = [i ** 2 for i in range(0, 9)]
    plt.plot(squares)
    plt.savefig("ch2_3.png")
    plt.show()


def ch2_4():
    x = np.linspace(0.0, 2 * np.pi, 500)
    # print(x)
    y = np.sin(x)
    plt.plot(x, y)
    plt.savefig("ch2_4.png")
    plt.show()


def ch2_5():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1)
    plt.plot(x, y2)
    plt.savefig("ch2_5.png")
    plt.show()


def ch2_6():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, x, y2)
    plt.savefig("ch2_6.png")
    plt.show()


"""
设定线条的宽度有两种：
1、linewidth=2   宽度的单位是 像素点
2、matplotlib.pyplot.rcParams设定线条宽度
"""


def ch2_6_1():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, lw=2)
    plt.plot(x, y2, linewidth=5)
    plt.savefig("ch2_6_1.png")
    plt.show()


def ch2_6_2():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.rcParams["lines.linewidth"] = 9
    plt.plot(x, y1)
    plt.plot(x, y2, linewidth=5)
    plt.savefig("ch2_6_2.png")
    plt.show()


def ch2_6_3():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.rcParams["lines.linewidth"] = 9
    plt.plot(x, y1, zorder=3)
    plt.plot(x, y2, zorder=2)
    plt.savefig("ch2_6_3.png")
    plt.show()


def ch2_7():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, color="c")
    plt.plot(x, y2, color="r")
    plt.savefig("ch2_7.png")
    plt.show()


def ch2_8():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, color="cyan")
    plt.plot(x, y2, color="red")
    plt.savefig("ch2_8.png")
    plt.show()


"""
设定色彩时，color参数名称马可以省略，例如：直接使用'c'代表青色(cyan),直接使用'r'代表红色(red)
"""


def ch2_9():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, 'c')
    plt.plot(x, y2, 'r')
    plt.savefig("ch2_9.png")
    plt.show()


def ch2_9_1():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, 'c', x, y2, 'r')
    plt.savefig("ch2_9_1.png")
    plt.show()


def ch2_10():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, color='#00ffff')
    plt.plot(x, y2, color='#ff0000')
    plt.savefig("ch2_10.png")
    plt.show()


def ch2_11():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, color=(0 / 255, 255 / 255, 255 / 255))
    plt.plot(x, y2, color=(255 / 255, 0 / 255, 0 / 255))
    plt.savefig("ch2_11.png")
    plt.show()


def ch2_12():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, color=(0 / 255, 255 / 255, 255 / 255, 0.8))
    plt.plot(x, y2, color=(255 / 255, 0 / 255, 0 / 255, 0.2))
    plt.savefig("ch2_12.png")
    plt.show()


def ch2_12_1():
    """
    色彩调色板
    Tableau Palette 可以翻译为色彩调色板，有时候可以看到一些设计师使用此当作色彩，使用方式如下：
    tab:blue        tab:brown       tab:orange       tab:pink       tab:green
    tab:gray        tab:red         tab:olive        tab:purple     tab:cyan
    """
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, color='tab:orange')
    plt.plot(x, y2, color='tab:purple')
    plt.savefig("ch2_12_1.png")
    plt.show()


def ch2_12_2():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, color='lawngreen')
    plt.plot(x, y2, color='coral')
    plt.savefig("ch2_12_2.png")
    plt.show()


def ch2_13():
    x = np.linspace(0.0, 2 * np.pi, 500)
    y1 = np.sin(x)
    y2 = np.cos(x)
    plt.plot(x, y1, color=('0.9'))
    plt.plot(x, y2, color=('0.3'))
    plt.savefig("ch2_13.png")
    plt.show()


def ch2_13_1():
    """
    建立线条样式
    ‘-’ 'solid' 默认实绩        '--'  'dashed'  虚线样式        '-.'  'dashdot'  虚点线样式      ':'  'dotted'  虚点样式
    :return:
    """
    d1 = [1, 2, 3, 4, 5, 6, 7, 8]
    d2 = [1, 3, 6, 10, 15, 21, 28, 36]
    d3 = [1, 4, 9, 16, 25, 36, 49, 64]
    d4 = [1, 7, 15, 26, 40, 57, 77, 100]

    plt.plot(d1, linestyle='solid')
    plt.plot(d2, linestyle='dotted')
    plt.plot(d3, linestyle='dashed')
    plt.plot(d4, linestyle='dashdot')

    plt.savefig("ch2_13_1.png")
    plt.show()


def ch2_13_2():
    d1 = [1, 2, 3, 4, 5, 6, 7, 8]
    d2 = [1, 3, 6, 10, 15, 21, 28, 36]
    d3 = [1, 4, 9, 16, 25, 36, 49, 64]
    d4 = [1, 7, 15, 26, 40, 57, 77, 100]

    plt.plot(d1, '-')
    plt.plot(d2, ':')
    plt.plot(d3, '--')
    plt.plot(d4, '-.')
    plt.savefig("ch2_13_2.png")
    plt.show()


def ch2_13_3():
    d1 = [1, 2, 3, 4, 5, 6, 7, 8]
    d2 = [1, 3, 6, 10, 15, 21, 28, 36]
    d3 = [1, 4, 9, 16, 25, 36, 49, 64]
    d4 = [1, 7, 15, 26, 40, 57, 77, 100]

    seq = [1, 2, 3, 4, 5, 6, 7, 8]
    plt.plot(seq, d1, 'g-', seq, d2, 'r:', seq, d3, 'y--', seq, d4, 'k-.')
    plt.savefig("ch2_13_3.png")
    plt.show()


def ch2_14():
    """
    线条上的节点样式
    '-'或'solid'  默认实线       '--'或'dashed'  虚线样式         '-.'或'dashdot'  虚点线样式
    ':'或'dotted'  虚点样式      '.'  点标记                      ','  像素标记
    'o'  圆标记                  'v'  三角形向下标记               ’^'  三角形向上标记
    '<'  左三角形                ‘>'  右三角形                      '1'  tri_down标记
    ‘2’  tri_up                 '3'  三左标记                      '4'  三右标记
    's'  方形标记                 'p'  五角标记                     '*'  星星标记
    '+'  加号标记                 'D'  钻石记号笔                    'd'  Thin_diamond标记
    'x'  X标记                    'H'  六边形1标记                  'h'  六边形2标记
    :return:
    """
    d1 = [1, 2, 3, 4, 5, 6, 7, 8]
    d2 = [1, 3, 6, 10, 15, 21, 28, 36]
    d3 = [1, 4, 9, 16, 25, 36, 49, 64]
    d4 = [1, 7, 15, 26, 40, 57, 77, 100]
    seq = [1, 2, 3, 4, 5, 6, 7, 8]

    plt.plot(seq, d1, '-', marker='*')
    plt.plot(seq, d2, '-', marker='o')
    plt.plot(seq, d3, '-', marker='^')
    plt.plot(seq, d4, '-', marker='s')
    plt.savefig("ch2_14.png")
    plt.show()


def ch2_14_1():
    d1 = [1, 2, 3, 4, 5, 6, 7, 8]
    d2 = [1, 3, 6, 10, 15, 21, 28, 36]
    d3 = [1, 4, 9, 16, 25, 36, 49, 64]
    d4 = [1, 7, 15, 26, 40, 57, 77, 100]
    seq = [1, 2, 3, 4, 5, 6, 7, 8]

    plt.plot(seq, d1, '-x', seq, d2, '-o', seq, d3, '-^', seq, d4, '-s')
    plt.savefig("ch2_14_1.png")
    plt.show()


def ch2_15():
    d1 = [10 for y in range(1, 9)]
    d2 = [20 for y in range(1, 9)]
    d3 = [30 for y in range(1, 9)]
    d4 = [40 for y in range(1, 9)]
    d5 = [50 for y in range(1, 9)]
    d6 = [60 for y in range(1, 9)]
    d7 = [70 for y in range(1, 9)]
    d8 = [80 for y in range(1, 9)]
    d9 = [90 for y in range(1, 9)]
    d10 = [100 for y in range(1, 9)]
    d11 = [110 for y in range(1, 9)]
    d12 = [120 for y in range(1, 9)]

    seq = [1, 2, 3, 4, 5, 6, 7, 8]
    plt.plot(seq, d1, '-1', seq, d2, '-2', seq, d3, '-3', seq, d4, '-4',
             seq, d5, '-s', seq, d6, '-p', seq, d7, '-*', seq, d8, '-+', seq, d9, '-D',
             seq, d10, '-d', seq, d11, '-H', seq, d12, '-h')
    plt.savefig("ch2_15.png")
    plt.show()


def ch2_15_1():
    x = np.linspace(0.0, 2 * np.pi, 50)
    y = np.sin(x)
    plt.plot(x, y, 'bo')
    plt.xlabel('angle')
    plt.ylabel('sin')
    plt.title('sine wave')
    plt.savefig("ch2_15_1.png")
    plt.show()


def ch2_16():
    x = np.linspace(0.1, 100, 10000)  # 建立含10000个元素的数组
    y = [(1 + 1 / x) ** x for x in x]
    plt.plot(x, y)
    plt.title('Euler Number')
    plt.savefig("ch2_16.png")
    plt.show()


def ch2_17():
    x = np.linspace(0.1, 100, 10000)
    y = [(1 + 1 / x) ** x for x in x]
    plt.plot(x, y, lw=3)
    plt.title('Euler Number', fontsize=24, loc='left', color='b')
    plt.savefig("ch2_17.png")
    plt.show()


def ch2_17_1():
    x = np.linspace(0.1, 100, 10000)
    y = [(1 + 1 / x) ** x for x in x]
    plt.plot(x, y)
    plt.title('Euler Number', fontsize=24, loc='left', color='b', fontweight='bold')
    plt.savefig("ch2_17_1.png")
    plt.show()

def ch2_17_2():
    x = np.linspace(0.1, 100, 10000)
    y = [(1 + 1 / x) ** x for x in x]
    plt.plot(x, y, lw=2)
    plt.title('Euler Number', fontsize=24, loc='left', color='b',fontweight='bold',fontstyle='italic')
    plt.savefig("ch2_17_2.png")
    plt.show()

def ch2_18():
    """
    x轴和y轴标题
    xlabel(),ylabel()
    plt.xlabel(label,**kwargs)
    plt.ylabel(label,**kwargs)
    labelpad:也可以使用rcParams['axes.labelpad']设定，它可以设定标题与图表边界的间距，包含刻度和刻度标签，默认是4.0
    loc:对于xlabel()函数center/left/right,此外，也可以使用rcParams['xaxis.labellocation']设定。
    loc:对于ylabel()函数，bottom/center/top,此外，也可以使用rcParams['yaxis.labellocation']设定。

    :return:
    """
    temperature=[23,22,20,24,22,22,23,20,17,18,
                 20,20,16,14,14,20,20,20,15,14,
                 14,14,14,16,16,16,18,21,21,20,
                 16]
    x=[x for x in range(1,len(temperature)+1)]
    plt.plot(x, temperature)
    plt.title('Weather Report',fontsize=24)
    plt.xlabel('Date')
    plt.ylabel('Temperature')
    plt.savefig("ch2_18.png")
    plt.show()

def ch2_19():
    """用中文字处理标题"""
    temperature=[23,22,20,24,22,22,23,20,17,18,
                 20,20,16,14,14,20,20,20,15,14,
                 14,14,14,16,16,16,18,21,21,20,20,
                 16]
    x=[x for x in range(1,len(temperature)+1)]
    plt.plot(x, temperature)
    plt.title('天气报表',fontsize=24)
    plt.xlabel('日期')
    plt.ylabel('温度')
    plt.savefig("ch2_19.png")
    plt.show()

def ch2_19_1():
    temperature=[23,22,20,24,22,22,23,20,17,18,
                 20,20,16,14,14,20,20,20,15,14,
                 14,14,14,16,16,16,18,21,21,20,
                 16]
    x=[x for x in range(1,len(temperature)+1)]
    plt.plot(x, temperature)
    plt.title('天气报表',fontsize=24)
    plt.xlabel('日期',loc='right')
    plt.ylabel('温度',loc='top')
    plt.savefig("ch2_19_1.png")
    plt.show()

def ch2_19_2():
    x=np.linspace(0,2*np.pi, 500)
    y1=np.sin(x)
    y2=np.cos(x)
    plt.plot(x, y1,color='c')
    plt.plot(x, y2,color='r')
    plt.title('sin和cos函数图')
    plt.savefig("ch2_19_2.png")
    plt.show()

def ch2_21():
    pict=img.imread("ch2_10.png")
    plt.imshow(pict)
    plt.axis('off')   #使用axis()取消显示坐标轴  axis()是matplotlib.pyplot子模块

    plt.show()

def ch2_23():
    pict=img.imread("jk.jpg")
    plt.axis('off')
    plt.title("洪锦魁")
    plt.imshow(pict)
    plt.show()

def ch2_24():
    pict=img.imread("jk.jpg")
    # plt.axis('off')
    plt.title("洪锦魁",fontsize=24)
    plt.imshow(pict)
    plt.show()

def ch2_25():
    pict=img.imread("jk.jpg")
    h,w,c=pict.shape
    print(f"文件高度    ={h}")
    print(f"文件宽度    ={w}")
    print(f"文件通道数  ={c}")
    plt.axis('off')
    plt.imshow(pict)
    plt.show()

def ch2_26():
    """获取matplotlib模块的全局性字典，使用的rcParams_list=plt.rcParams.key()"""
    mat_rcParams=plt.rcParams.keys()
    print(type(mat_rcParams))
    print("以下是matplotlib完整的内容")
    print(mat_rcParams)
    plt.show()

def ch2_27():
    """matplotlib模块内还有matplotlibrc文件，此文件也记载了绘制图表的默认值数据
    可以使用下列方式打开：
    print(plt.rcParams)
    print(plt.rcParamsDefault)
    """
    print("以下是matplotlibrc文件内容")
    print(plt.rcParams)

    print("以下是matplotlib文件内容")
    print(plt.rcParamsDefault)

    plt.show()




if __name__ == "__main__":
    # ch2_1()
    # ch2_2()
    # ch2_3()
    # ch2_4()
    # ch2_5()
    # ch2_6()
    # ch2_6_1()
    # ch2_6_2()
    # ch2_6_3()
    # ch2_7()
    # ch2_8()
    # ch2_9()
    # ch2_9_1()
    # ch2_10()
    # ch2_11()
    # ch2_12()
    # ch2_12_1()
    # ch2_12_2()
    # ch2_13()
    # ch2_13_1()
    # ch2_13_2()
    # ch2_13_3()
    # ch2_14()
    # ch2_14_1()
    # ch2_15()
    # ch2_15_1()
    # ch2_16()
    # ch2_17()
    # ch2_17_1()
    # ch2_17_2()
    # ch2_18()
    # ch2_19()
    # ch2_19_1()
    # ch2_19_2()
    # ch2_21()
    # ch2_23()
    # ch2_24()
    # ch2_25()
    # ch2_26()
    ch2_27()
