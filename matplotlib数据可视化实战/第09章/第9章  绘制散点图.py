import numpy as np
import matplotlib.pyplot as plt
import itertools as it

plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False


def ch9_1():
    plt.scatter(5, 5)
    plt.savefig("ch9_1.png")
    plt.show()


def ch9_2():
    x = [x for x in range(1, 6)]
    y = [y * y for y in x]
    plt.scatter(x, y, color='lightgreen', edgecolor='b', s=60)

    plt.savefig("ch9_2.png")
    plt.show()


def ch9_3():
    x = [x for x in range(1, 101)]
    y = [y * y for y in x]
    plt.scatter(x, y, color='g')
    plt.savefig("ch9_3.png")
    plt.show()


def ch9_4():
    x = np.linspace(0.0, 2 * np.pi, 50)
    y1 = np.sin(x)
    plt.scatter(x, y1, color='b', marker='x')
    y2 = np.cos(x)
    plt.scatter(x, y2, color='g', marker='x')
    plt.xlabel('角度')
    plt.ylabel('正弦波值')
    plt.title('sin()函数曲线和cos()函数曲线', fontsize=16)
    plt.savefig("ch9_4.png")
    plt.show()


def ch9_5():
    colorused = ['b', 'c', 'g', 'k', 'm', 'r', 'y']
    x = np.linspace(0.0, 2 * np.pi, 50)
    y1 = np.sin(x)
    colors = []
    for i in range(50):
        colors.append(np.random.choice(colorused))
    plt.scatter(x, y1, color=colors, marker='*')
    y2 = np.cos(x)
    plt.scatter(x, y2, color=colors, marker='s')
    plt.xlabel('角度')
    plt.ylabel('正弦波值')
    plt.title('sin()函数曲线和cos()函数曲线', fontsize=16)
    plt.savefig("ch9_5.png")
    plt.show()


def ch9_6():
    colorused = it.cycle(['b', 'c', 'g', 'k', 'm', 'r', 'y'])  # 定义颜色
    x = np.linspace(1, 10, 10)
    y = np.random.random((7, 10))
    for yy in y:
        plt.scatter(x, yy, c=next(colorused), marker='*')

    plt.xticks(np.arange(0, 11, step=1.0))

    plt.savefig("ch9_6.png")
    plt.show()


def ch9_7():
    points = 30
    x = np.random.randint(1, 11, points)
    y = np.random.randint(1, 11, points)
    colors = np.random.rand(points)
    plt.scatter(x, y, c=colors)
    plt.xticks(np.arange(0, 11, step=1.0))
    plt.yticks(np.arange(0, 11, step=1.0))

    plt.savefig("ch9_7.png")
    plt.show()


def ch9_8():
    points = 30
    x = np.random.randint(1, 11, points)
    y = np.random.randint(1, 11, points)
    colors = np.random.rand(points)
    size = (30 * np.random.rand(points)) ** 2
    plt.scatter(x, y, c=colors, s=size)
    plt.xticks(np.arange(0, 12, step=1.0))
    plt.yticks(np.arange(0, 12, step=1.0))
    plt.savefig("ch9_8.png")
    plt.show()


def ch9_9():
    np.random.seed(5)
    x = np.random.rand(10)
    y = np.random.rand(10)

    colors = np.array(['b', 'c', 'g', 'k', 'm', 'r', 'y', 'pink', 'purple', 'orange'])
    # 建立1*3的子图
    fig, axs = plt.subplots(nrows=1, ncols=3, sharex=True, sharey=True)
    # 建立多边形标记
    axs[0].scatter(x, y, s=75, c=colors, marker=(5, 0))
    axs[0].set_title("多边形marker=(5,0)")
    axs[0].axis('square')

    # 建立星形标记
    axs[1].scatter(x, y, s=75, c=colors, marker=(5, 1))
    axs[1].set_title("星形marker=(5,1)")
    axs[1].axis('square')

    # 建立钻石形标记
    axs[2].scatter(x, y, s=75, c=colors, marker=(5, 2))
    axs[2].set_title("钻石形marker=(5,2)")
    axs[2].axis('square')

    plt.tight_layout()
    plt.savefig("ch9_9.png")
    plt.show()


def ch9_10():
    np.random.seed(20)
    x = np.random.rand(10)
    y = np.random.rand(10)
    colors = np.array(['b', 'c', 'g', 'k', 'm', 'r', 'y', 'pink', 'purple', 'orange'])

    # 建立2*3的子图
    fig, axs = plt.subplots(nrows=2, ncols=3, sharex=True, sharey=True)

    # 建立alpha标记
    axs[0, 0].scatter(x, y, s=100, c=colors, marker=r'$\alpha$')
    axs[0, 0].set_title(r'${alpha=}\alpha$' + '标记', c='b')
    axs[0, 0].axis('square')

    # 建立beta标记
    axs[0, 1].scatter(x, y, s=100, c=colors, marker=r'$\beta$')
    axs[0, 1].set_title(r'${beta=}\beta$' + '标记', c='b')
    axs[0, 1].axis('square')

    # 建立gamma标记
    axs[0, 2].scatter(x, y, s=100, c=colors, marker=r'$\gamma$')
    axs[0, 2].set_title(r'${gamma=}\gamma$' + '标记', c='b')
    axs[0, 2].axis('square')

    # 建立clubsuit标记
    axs[1, 0].scatter(x, y, s=100, c=colors, marker=r'$\clubsuit$')
    axs[1, 0].set_title(r'${clubsuit=}\clubsuit$' + '标记', c='b')
    axs[1, 0].axis('square')

    # 建立spadesuit标记
    axs[1, 1].scatter(x, y, s=100, c=colors, marker=r'$\spadesuit$')
    axs[1, 1].set_title(r'${spadesuit=}\spadesuit$' + '标记', c='b')
    axs[1, 1].axis('square')

    # 建立heartsuit标记
    axs[1, 2].scatter(x, y, s=100, c=colors, marker=r'$\heartsuit$')
    axs[1, 2].set_title(r'${heartsuit=}\heartsuit$' + '标记', c='b')
    axs[1, 2].axis('square')

    plt.tight_layout()
    plt.savefig("ch9_10.png")
    plt.show()


def ch9_11():
    points = 10
    colors = np.array(['b', 'c', 'g', 'k', 'm', 'r', 'y', 'pink', 'purple', 'orange'])
    x = np.random.randint(1, 11, points)
    y1 = np.random.randint(1, 11, points)
    y2 = np.random.randint(1, 11, points)
    plt.scatter(x, y1, c=colors, label='Circle')
    plt.scatter(x, y2, c=colors, marker='*', label='Star')
    plt.xticks(np.arange(0, 11, step=1.0))
    plt.yticks(np.arange(0, 11, step=1.0))
    plt.legend()
    plt.savefig("ch9_11.png")
    plt.show()

def ch9_12():
    a=np.array([2,3,4,5,6])
    print(f'a={a}')
    b=np.ma.masked_where(a>3,a)
    print(f'b={b}')
    for x in b:
        print(x)
        
def  ch9_13():
    np.random.seed(10)
    N=50
    r=0.5
    x=np.random.rand(N)
    y = np.random.rand(N)
    area=[]
    for i in range(N):
        area.append(30)
    colorused=['b', 'c', 'g', 'k', 'm', 'r', 'y']

    colors=[]
    for i in range(N):
        colors.append(np.random.choice(colorused))

    area1=np.ma.masked_where(x<r,area)                  #边界线0.5内区域屏蔽，小于0.5的都给屏蔽掉
    area2=np.ma.masked_where(x>=r,area)
    # 大于或等于0.5绘制星形，小于0.5绘制圆形
    plt.scatter(x,y,s=area1,marker="*",c=colors)
    plt.scatter(x,y,s=area2,marker="o",c=colors)
    # 绘制边界线
    plt.plot((0.5,0.5),(0,1.0))                 #绘制边界线
    plt.xticks(np.arange(0,1.1,step=0.1))
    plt.yticks(np.arange(0,1.1,step=0.1))

    plt.savefig("ch9_13.png")
    plt.show()

def ch9_14():
    np.random.seed(10)
    N=50
    r=0.5
    x=np.random.rand(N)
    y = np.random.rand(N)
    area=np.random.randint(20,100,N)
    colorused=['b', 'c', 'g', 'k', 'm', 'r', 'y']
    colors=[]
    for i in range(N):
        colors.append(np.random.choice(colorused))

    r1=np.sqrt(x**2+y**2)
    area1=np.ma.masked_where(r1<r,area)
    area2=np.ma.masked_where(r1>=r,area)

    # 大于或等于0.5绘制星形，小于0.5绘制圆形
    plt.scatter(x,y,s=area1,marker="*",c=colors)
    plt.scatter(x,y,s=area2,marker="o",c=colors)

    # 计算0.5pi的弧度，依据弧度产生的坐标点绘制边界线
    radian = np.arange(0,np.pi/2,0.01)
    plt.plot(r*np.cos(radian),r*np.sin(radian))
    plt.xticks(np.arange(0,1.1,step=0.1))
    plt.yticks(np.arange(0,1.1,step=0.1))
    plt.savefig("ch9_14.png")
    plt.show()

def ch9_15():
    trials=100_0000
    Hits=0
    for i in range(trials):
        x=np.random.random()*2-1
        y=np.random.random()*2-1
        if x*x +y*y<=1:
            Hits+=1
    PI=4*Hits/trials
    print(f'Pi={PI}')

def ch9_16():
    trial=2000
    Hits = 0

    radius=50
    for i in range(trial):
        x=np.random.randint(1,100)
        y=np.random.randint(1,100)
        if np.sqrt((x-50)**2+(y-50)**2)<radius:         #在圆内
            plt.scatter(x,y,marker='.',c='y')
            Hits += 1
        else:
            plt.scatter(x,y,marker='.',c='g')

    plt.axis('equal')

    plt.savefig("ch9_16.png")
    plt.show()







if __name__ == '__main__':
    # ch9_1()
    # ch9_2()
    # ch9_3()
    # ch9_4()
    # ch9_5()
    # ch9_6()
    # ch9_7()
    # ch9_8()
    # ch9_9()
    # ch9_10()
    # ch9_11()
    # ch9_12()
    # ch9_13()
    # ch9_14()
    # ch9_15()
    ch9_16()




