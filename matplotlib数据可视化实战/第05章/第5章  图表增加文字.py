import numpy as np
import matplotlib as mpl
import matplotlib.pyplot as plt
from scipy.optimize import minimize_scalar

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False


def ch5_1():
    """在图表内标记文字语法"""
    """
    plt.text(x,y,s,fontdict=None,**kwargs)
    x,y:文字输出的左下角坐标，x,y不是绝对刻度，而是相对坐标刻度，大小会随着坐标刻度增减。
    s:输出的字符串
    fontdict:使用字典设定文本属性
    alpha:
    backgroundcolor:背景颜色
    bbox:用文本框显示文字
    color或c:文字颜色
    fontfamily:字体
    fontsize:浮点数、或者是：xx-small,x-small,small,medium,large,x-large,xx-large
    fontstretch或stretch:0~1000的数字，或是ultra-condensed,extra-condensed,condensed
                                            semi-condensed,normal,semi-expanded,expanded,
                                            extra-expanded,ultra-expanded
    fontweight或weight:0~1000的数字，或是ultralight,light,normal,regular,book,medium,roman,semibold,
                                        demi,bold,heavy,extrabold,black
    horizontalalignment或ha:水平居中，可以是center,left,right
    rotation:旋转角度
    transform:图表轴的转换
    verticalalignment或va:垂直居中，可以是center,top,bottom,baseline,centerbaseline
    wrap:可设定是否自动换行
    zorder:输出顺序
    
    """
    squares = [x ** 2 for x in range(9)]
    plt.plot(squares)
    plt.axis([0, 8, 0, 70])
    x = 2
    y = 30
    plt.plot(x, y, 'bo')
    plt.text(x, y, '深智数字')
    plt.grid(True)

    plt.savefig('ch5_1.png', dpi=300)
    plt.show()


def ch5_2():
    def fmax(x):
        """计算最大值"""
        return (-(-3 * x ** 2 + 12 * x - 9))

    def f(x):
        # "求解方程式"
        return (-3 * x ** 2 + 12 * x - 9)

    a = -3
    b = 12
    c = -9
    r1 = (-b + (b ** 2 - 4 * a * c) ** 0.5) / (2 * a)
    r1_y = f(r1)
    plt.text(r1 + 0.1, r1_y + -0.2, '(' + str(round(r1, 2)) + ',' + str(0) + ')')
    plt.plot(r1, r1_y, '-o')
    print('root1 = ', r1)

    r2 = (-b - (b ** 2 - 4 * a * c) ** 0.5) / (2 * a)
    r2_y = f(r2)
    plt.text(r2 - 0.5, r2_y - 0.2, '(' + str(round(r2, 2)) + ',' + str(0) + ')')
    plt.plot(r2, r2_y, '-o')
    print('root2 = ', r2)

    # 计算最大值
    r = minimize_scalar(fmax)
    print("当x是 %4.2f 时，有函数最大值 %4.2f" % (r.x, f(r.x)))
    plt.text(r.x - 0.25, f(r.x) - 0.7, '(' + str(round(r.x, 2)) + ',' + str(round(f(r.x), 2)) + ')')
    plt.plot(r.x, f(r.x), '-o')

    # 绘制此函数图形
    x = np.linspace(0, 4, 50)
    y = -3 * x ** 2 + 12 * x - 9
    plt.plot(x, y, color='b')
    plt.grid(True)
    plt.savefig('ch5_2.png', dpi=300)
    plt.show()

def ch5_3():
    """段落文字输出的应用"""

    plt.axis([0,10,0,10])
    s=("Ming-Chi Institure of Technology is a good school in Taiwan."
       "I love this school."
       "The school is located in New Taipei City.")

    plt.text(5,10,s,family='Old English Text MT',style='oblique',
             ha='center',fontsize=15,va='top',wrap=True)
    plt.text(5,1,s,c='b',ha='left',rotation=15,wrap=True)
    plt.text(6,4,s,c='g',ha='left',rotation=15,wrap=True)
    plt.text(5,4,s,c='m',ha='right',rotation=-15,wrap=True)
    plt.text(-1,1,s,c='y',ha='left',rotation=-15,wrap=True)

    plt.savefig('ch5_3.png', dpi=300)
    plt.show()

def ch5_4():
    plt.axis([0,10,0,10])
    s1=("明志科技大学是台湾的好大学")
    plt.text(5,8,s1,ha='center',fontsize=16,va='top',wrap=True)
    s2=("Ming-Chi Institure of Technology is a good school in Taiwan."
       "I love this school."
       "The school is located in New Taipei City.")
    plt.text(5,1,s2+'1',c='b',ha='left',rotation=15,wrap=True)
    plt.text(6,4,s2+'2',c='g',ha='left',rotation=15,wrap=True)
    plt.text(5,4,s2+'3',c='m',ha='right',rotation=-15,wrap=True)
    plt.text(-1,1,s2+'4',c='y',ha='left',rotation=-15,wrap=True)

    plt.savefig('ch5_4.png', dpi=300)
    plt.show()

def ch5_5():
    """使用bbox参数建立文本框字符串"""
    """
    circl:圆形，默认pad=0.3
    DArrow:双向箭头，默认pad=0.3
    LArrow:左箭头，默认pad=0.3
    RArrow:右箭头，默认pad=0.3
    Round:圆角矩形，默认pad=0.3，rounding_size=None
    Round4:圆角矩形，默认pad=0.3,rounding_size=None
    Roundtooth:圆齿，默认pad=0.3，tooth_size=None
    Sawtooth:锯齿，默认pad=0.3，tooth_size=None
    Square:矩形，默认pad=0.3
    """
    s1="明志工专"
    plt.text(0.7,0.7,s1,size=30,rotation=30,
             ha='center',va='center',
             bbox=dict(boxstyle='round',
                       ec='g',
                       fc='lightgreen'
                       )
             )

    s2="明志科技大学"
    plt.text(0.5,0.35,s2,size=20,ha='right',va='top',
             bbox=dict(boxstyle='circle',
                       ec='y',
                       fc='lightyellow',
                       )
             )

    plt.savefig('ch5_5.png', dpi=300)
    plt.show()

def ch5_6():
    s="明志科技大学"
    s1="Ming-Chi University of Technology"

    plt.text(0.1,0.2,s,size=20,
             ha='left',va='center',
             bbox=dict(boxstyle='square',
                       ec='g',
                       fc='lightgreen',
                       )
             )
    plt.text(0.1,0.4,s,size=20,
             ha='left',va='center',
             bbox=dict(boxstyle='sawtooth',
                       ec='y',
                       fc='lightgreen',
                       )
             )
    plt.text(0.1,0.6,s,size=20,
             ha='left',va='center',
             bbox=dict(boxstyle='Roundtooth',
                       ec='y',
                       fc='lightgreen',)
             )
    plt.text(0.6,0.2,s,size=20,
             ha='left',va='center',
             bbox=dict(boxstyle='DArrow',
                       ec='y',
                       fc='lightgreen',
                       )
             )
    plt.text(0.6,0.4,s,size=20,
             ha='left',va='center',
             bbox=dict(boxstyle='LArrow',
                       ec='y',
                       fc='lightgreen',
                       )
             )
    plt.text(0.6,0.6,s,size=20,
             ha='left',va='center',
             bbox=dict(boxstyle='RArrow',
                       ec='y',
                       fc='lightgreen',
                       )
             )
    plt.text(0.1,0.8,s1,size=18,
             ha='left',va='center',
             bbox=dict(boxstyle='Square',
                       ec='y',
                       fc='lightgreen',
                       )
             )
    plt.savefig('ch5_6.png', dpi=300)
    plt.show()

def ch5_7():
    """应用**kwargs参数输出字符串"""
    """
    我们也可用字典设定**kwargs参数，
    """
    my_kwargs=dict(ha='center',va='top',fontsize=50,color='b')
    plt.text(0.5,0.5,"明志科技大学",**my_kwargs)
    plt.savefig('ch5_7.png', dpi=300)
    plt.show()



if __name__ == '__main__':
    # ch5_1()
    # ch5_2()
    # ch5_3()
    # ch5_4()
    # ch5_5()
    # ch5_6()
    ch5_7()



