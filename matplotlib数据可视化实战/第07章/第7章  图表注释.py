import numpy as np
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = ['Microsoft JhengHei']
plt.rcParams['axes.unicode_minus'] = False


def ch7_1():
    x = np.linspace(0.0, np.pi, 500)
    y = np.cos(2 * np.pi * x)
    plt.plot(x, y, 'm', lw=2)
    plt.annotate('局部极大值',
                 xy=(2, 1),
                 xytext=(2.5, 1.2),
                 arrowprops=dict(facecolor='black', shrink=0.05)
                 )
    plt.ylim(-1.5, 1.5)

    plt.savefig('ch7_1.png', dpi=300)
    plt.show()


def ch7_2():
    x = np.linspace(0.0, np.pi, 500)
    y = np.cos(2 * np.pi * x)
    plt.plot(x, y, 'm', lw=2)
    plt.annotate('局部最大值',
                 xy=(2, 1),
                 xytext=(2.5, 1.2),
                 arrowprops=dict(facecolor='y', shrink=0.05)
                 )
    plt.ylim(-1.5, 1.5)

    plt.savefig('ch7_2.png', dpi=300)
    plt.show()


def ch7_3():
    x = np.linspace(0.0, np.pi, 500)
    y = np.cos(2 * np.pi * x)
    plt.plot(x, y, 'm', lw=2)
    plt.annotate('局部最大值',
                 xy=(2, 1),
                 xytext=(2.5, 1.2),
                 arrowprops=dict(shrink=0.05)
                 )
    plt.ylim(-1.5, 1.5)
    plt.savefig('ch7_3.png', dpi=300)
    plt.show()


def ch7_4():
    x = np.linspace(0.0, np.pi, 500)
    y = np.cos(2 * np.pi * x)
    plt.plot(x, y, 'm', lw=2)
    plt.annotate('局部最大值',
                 xy=(2, 1),
                 xytext=(2.5, 1.2),
                 arrowprops=dict(edgecolor='g', facecolor='y', shrink=0.05)
                 )
    plt.ylim(-1.5, 1.5)
    plt.savefig('ch7_4.png', dpi=300)
    plt.show()


def ch7_5():
    fig, ax = plt.subplots(figsize=(4, 4))
    ax.annotate('Annotate',
                xy=(0.2, 0.2),
                xytext=(0.7, 0.8),
                arrowprops=dict(arrowstyle='->', connectionstyle='arc')
                )

    plt.savefig('ch7_5.png', dpi=300)
    plt.show()


def ch7_6():
    fig, ax = plt.subplots(figsize=(4, 4))
    ax.annotate('Annotate',
                xy=(0.2, 0.2),
                xytext=(0.7, 0.8),
                arrowprops=dict(arrowstyle='->', connectionstyle='angle')
                )
    plt.savefig('ch7_6.png', dpi=300)
    plt.show()


def ch7_7():
    def demo(ax, connectionstyle):
        """绘制子图与箭头样式说明"""
        x1, y1 = 0.3, 0.2
        x2, y2 = 0.8, 0.6
        ax.plot([x1, x2], [y1, y2], 'g.')
        ax.annotate("",
                    xy=(x1, y1),
                    xytext=(x2, y2),
                    arrowprops=dict(arrowstyle="->", color="m", shrinkA=5, shrinkB=5, connectionstyle=connectionstyle,
                                    )
                    )
        ax.text(0.1, 0.96, connectionstyle.replace(",", ",\n"),
                transform=ax.transAxes, ha="left", va="top", c='b'
                )

    # 主程序开始
    fig, axs = plt.subplots(3, 5, figsize=(7, 6.2))
    demo(axs[0, 0], "angle3,angleA=90,angleB=0")
    demo(axs[1, 0], "angle3,angleA=0,angleB=90")
    demo(axs[0, 1], "angle,angleA=-90,angleB=180,rad=0")
    demo(axs[1, 1], "angle,angleA=90,angleB=180,rad=5")
    demo(axs[2, 1], "angle,angleA=-90,angleB=10,rad=5")
    demo(axs[0, 2], "arc3,rad=0.")
    demo(axs[1, 2], "arc3,rad=0.3")
    demo(axs[2, 2], "arc3,rad=-0.3")
    demo(axs[0, 3], "arc,angleA=-90,angleB=0,armA=30,armB=30,rad=0")
    demo(axs[1, 3], "arc,angleA=-90,angleB=0,armA=30,armB=30,rad=5")
    demo(axs[2, 3], "arc,angleA=-90,angleB=0,armA=0,armB=40,rad=0")
    demo(axs[0, 4], "bar,fraction=0.3")
    demo(axs[1, 4], "bar,fraction=-0.3")
    demo(axs[2, 4], "bar,angle=180,fraction=-0.3")
    # 取消刻度标记和标签
    for ax in axs.flat:
        ax.set(xlim=(0, 1), ylim=(0, 1.25), xticks=[], yticks=[])

    plt.savefig('ch7_7.png', dpi=300)
    plt.show()


def ch7_8():
    plt.subplots(figsize=(4, 4))
    plt.annotate("Simple",
                 xy=(0.2, 0.2),
                 xytext=(0.7, 0.8),
                 size=20, va="center", ha="center",
                 color='b',
                 arrowprops=dict(arrowstyle="simple", color='g', connectionstyle='arc3,rad=-0.3'),
                 )

    plt.savefig('ch7_8.png', dpi=300)
    plt.show()


def ch7_9():
    plt.subplots(figsize=(4, 4))
    plt.annotate("fancy",
                 xy=(0.2, 0.2),
                 xytext=(0.7, 0.8),
                 size=20, va="center", ha="center",
                 color='b',
                 bbox=dict(boxstyle="round4", fc="lightyellow"),
                 arrowprops=dict(arrowstyle="fancy", color='g', connectionstyle='arc3,rad=-0.3'),
                 )
    plt.savefig('ch7_9.png', dpi=300)
    plt.show()


def ch7_10():
    plt.subplots(figsize=(4, 4))
    plt.annotate("wedge",
                 xy=(0.2, 0.2),
                 xytext=(0.7, 0.8),
                 size=20, va="center", ha="center",
                 color='b',
                 bbox=dict(boxstyle="round4", fc="lightyellow"),
                 arrowprops=dict(arrowstyle="wedge", color='g', connectionstyle='arc3,rad=-0.3'),
                 )

    plt.annotate("wedge",
                 xy=(0.2, 0.2),
                 xytext=(0.7, 0.8),
                 size=20, va="center", ha="center",
                 color='b',
                 bbox=dict(boxstyle="round4", fc="lightyellow"),
                 arrowprops=dict(arrowstyle="wedge", color='m', connectionstyle='arc3,rad=0.3'),
                 )

    plt.savefig('ch7_10.png', dpi=300)
    plt.show()



def ch7_11():
    fig = plt.figure(figsize=(8, 8))
    ax = fig.add_subplot(projection='polar')

    # 生成阿基米德螺线数据
    r = np.linspace(0, 1, 1000)
    theta = 2 * 2 * np.pi * r  # 2圈的阿基米德螺线

    # 绘制螺线
    ax.plot(theta, r, color='g', lw=3)

    # 选择螺线上的一个点进行注释
    i = 500
    radius, this_theta = r[i], theta[i]

    # 在螺线上标记这个点
    ax.plot(this_theta, radius, 'ro', markersize=8)  # 只标记一个点，而不是所有点

    # 极坐标图中的注释
    # 注意：在极坐标图中，xy坐标是(theta, r)，而xytext可以使用数据坐标或其他坐标系统
    ax.annotate('极坐标文字注释',
                xy=(this_theta, radius),  # 注释指向的点（极坐标）
                xytext=(this_theta + 0.8, radius + 0.2),  # 注释文本的位置（使用数据坐标）
                color='b',
                fontsize=12,
                fontweight='bold',
                # 使用数据坐标系统，更适合极坐标图
                textcoords='data',
                # 箭头属性
                arrowprops=dict(
                    arrowstyle="->",
                    color='m',
                    lw=2,
                    shrinkA=5,  # 箭头起点与注释点的距离
                    shrinkB=5  # 箭头终点与文本的距离
                ),
                # 修复了拼写错误：horizontalalignment
                horizontalalignment='left',
                verticalalignment='bottom'
                )

    # 设置极坐标图的属性
    ax.set_title('极坐标图注释示例', fontsize=16, pad=20)
    ax.grid(True)

    plt.savefig('ch7_11.png', dpi=300, bbox_inches='tight')
    plt.show()


"""
def ch7_11():
    fig = plt.figure()
    ax = fig.add_subplot(projection='polar')
    r = np.linspace(0, 1, 1000)
    theta = 2 * 2 * np.pi * r
    ax.plot(theta, r, color='g', lw=3)

    i = 500
    radius, this_theta = r[i], theta[i]
    ax.plot(theta,r, 'o')
    ax.annotate('极坐标文字注释',
                xy=(this_theta, radius),
                xytext=(0.8, 0.2),
                color='b',
                textcoords='figure fraction',
                arrowprops=dict(arrowstyle="->", color='m'),
                horizontalaligment='left',
                verticalalignment='bottom',
                )

    plt.savefig('ch7_11.png', dpi=300)
    plt.show()
"""


if __name__ == '__main__':
    # ch7_1()
    # ch7_2()
    # ch7_3()
    # ch7_4()
    # ch7_5()
    # ch7_6()
    # ch7_7()
    # ch7_8()
    # ch7_9()
    # ch7_10()
    ch7_11()
