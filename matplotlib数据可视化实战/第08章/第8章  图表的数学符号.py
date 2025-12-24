import matplotlib.pyplot as plt
import numpy as np
from matplotlib.ticker import MultipleLocator,FuncFormatter

# plt.rcParams['mathtext.default'] ='regular'

def ch8_1():
    plt.title(r"$\pi$", fontsize=20,color='b',fontweight='bold')

    plt.savefig("ch8_1.png", dpi=300)
    plt.show()

def ch8_2():
    plt.title(r"${2}\pi$", fontsize=20,color='b',fontweight='bold')     #{}
    plt.savefig("ch8_2.png", dpi=300)
    plt.show()

def ch8_3():
    plt.title(r"${2}\pi > {5} $", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_3.png", dpi=300)
    plt.show()

def ch8_4():
    plt.title(r"$\pi r^{2}$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_4.png", dpi=300)
    plt.show()

def ch8_5():
    plt.title(r"$H_{2}O$")
    plt.savefig("ch8_5.png", dpi=300)
    plt.show()

def ch8_6():
    plt.title(r"$\frac {7}{9}$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_6.png", dpi=300)
    plt.show()

def ch8_7():
    plt.title(r"$\frac{7-\frac{3}{2x}}{9}$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_7.png", dpi=300)
    plt.show()

def ch8_8():
    plt.title(r"$\binom{7}{9}$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_8.png", dpi=300)
    plt.show()

def ch8_9():
    plt.title(r"$\genfrac{}{}{0}{}{7}{9}$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_9.png", dpi=300)
    plt.show()

def ch8_10():
    plt.title(r"$(\frac{7-\frac{3}{2x}}{9})$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_10.png", dpi=300)
    plt.show()

def ch8_11():
    plt.title(r"$\left(\frac{7-\frac{3}{2x}}{9}\right)$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_11.png", dpi=300)
    plt.show()

def ch8_12():
    plt.title(r"$\sqrt{7}$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_12.png", dpi=300)
    plt.show()

def ch8_13():
    plt.title(r"$\sqrt[3]{a}$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_13.png", dpi=300)
    plt.show()

def ch8_14():
    plt.title(r"$\sum_{i=0}^\infty x_i$", fontsize=15,color='b',fontweight='bold')
    plt.savefig("ch8_14.png", dpi=300)
    plt.show()

def ch8_15():
    plt.title(r"$\alpha^2 > \beta_i$")
    plt.savefig("ch8_15.png", dpi=300)
    plt.show()

def ch8_16():
    plt.title(r"$\Omega vs \Delta$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_16.png", dpi=300)
    plt.show()

def ch8_17():
    plt.title(r"$\Omega \quad vs \quad \Delta$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_17.png", dpi=300)
    plt.show()

def ch8_18():
    """如果觉得上述空格太大，也可以使用符号增加一点空格"""
    plt.title(r"$\Omega  \/vs\/  \Delta$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_18.png", dpi=300)
    plt.show()

def ch8_19():
    # plt.rcParams['mathtext.default'] = 'regular'
    plt.title(r"$y(t) = \mathcal{A}\mathrm{cos}(2\pi \omega t)$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_19.png", dpi=300)
    plt.show()

def ch8_20():
    """重新设计程序，将数学符号改为文书使用的正常字体regular"""
    plt.rcParams['mathtext.default'] = 'regular'

    plt.title(r"$y(t) = \mathcal{A} \mathrm{cos}(2\pi \omega t)$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_20.png", dpi=300)
    plt.show()

def ch8_21():
    """
    上述A和cos之间如果可以有适度间距会列好。
    :return:
    """
    plt.rcParams['mathtext.default'] = 'regular'

    plt.title(r"$y(t) = \mathcal{A} \/ \mathrm{cos}(2\pi \omega t)$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_21.png", dpi=300)
    plt.show()

def ch8_22():
    # plt.rcParams['mathtext.fontset'] = 'dejavusans'
    # plt.rcParams['mathtext.fontset'] = 'dejavuserif'
    # plt.rcParams['mathtext.fontset'] = 'cm'
    # plt.rcParams['mathtext.fontset'] = 'stix'
    plt.rcParams['mathtext.fontset'] = 'stixsans'
    plt.title(r"$y(t) = A\/cos(2\pi \omega t)$", fontsize=20,color='b',fontweight='bold')
    plt.savefig("ch8_22.png", dpi=300)
    plt.show()

def ch8_23():
    def piformat(x,pos):
        """刻度间距是1/2Pi"""
        return r"$\frac{%d\pi}{%d}$" % (int(np.round(x/(np.pi/2))),2)

    plt.rcParams['font.family'] = ['Microsoft JhengHei']
    plt.rcParams['axes.unicode_minus'] = False
    x=np.linspace(0,2*np.pi,100)
    y=np.sin(x)
    fig=plt.figure()
    ax=fig.add_subplot()
    ax.plot(x,y,label="sin(x)",color='g',linewidth=3)
    # 建立刻度间距pi/2
    ax.xaxis.set_major_locator(MultipleLocator(np.pi/2))
    # 建立刻度标签
    ax.xaxis.set_major_formatter(FuncFormatter(piformat))
    plt.title('sin()函数的刻度标签是数学符号')
    plt.grid(True)
    plt.savefig("ch8_24.png", dpi=300)
    plt.show()



if __name__ == '__main__':
    # ch8_1()
    # ch8_2()
    # ch8_3()
    # ch8_4()
    # ch8_5()
    # ch8_6()
    # ch8_7()
    # ch8_8()
    # ch8_9()
    # ch8_10()
    # ch8_11()
    # ch8_12()
    # ch8_13()
    # ch8_14()
    # ch8_15()
    # ch8_16()
    # ch8_17()
    # ch8_18()
    # ch8_19()
    # ch8_20()
    # ch8_21()
    # ch8_22()
    ch8_23()



















