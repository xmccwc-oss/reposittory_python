import numpy as np
import matplotlib.pyplot as plt

from matplotlib数据可视化实战.matplotlib程序实例.程序实例.ch10.ch10_1 import y

plt.rcParams['font.family'] = ['Microsoft JhengHei']
plt.rcParams['axes.unicode_minus'] = False


def ch10_1():
    x = np.arange(100)
    y = x
    t = x
    # plt.scatter(x,y,c=t,cmap=plt.cm.Blues)
    plt.scatter(x, y, c=t, cmap='rainbow')

    plt.savefig('ch10_1.png', dpi=300)
    plt.show()


def ch10_2():
    x = np.linspace(0.0, 2 * np.pi, 50)
    y1 = np.sin(x)
    plt.scatter(x, y1, c=x, cmap='rainbow', marker='*')
    y2 = np.cos(x)
    plt.scatter(x, y2, c=x, cmap='rainbow', marker='s')

    plt.xlabel('角度')
    plt.ylabel('正弦波值')
    plt.title('sin()函数曲线和cos()函数曲线', fontsize=16)

    plt.savefig('ch10_2.png', dpi=300)
    plt.show()


def ch10_3():
    x = np.linspace(0.0, 2 * np.pi, 50)
    y1 = np.sin(x)
    plt.scatter(x, y1, c=y1, cmap='rainbow', marker='o')
    y2 = np.cos(x)
    plt.scatter(x, y2, c=y2, cmap='rainbow', marker='s')

    plt.xlabel('角度')
    plt.ylabel('正弦波值')
    plt.title("sin()函数曲线和cos()函数曲线")

    plt.savefig('ch10_3.png', dpi=300)
    plt.show()


def ch10_4():
    xpt = np.linspace(0, 5, 500)
    ypt = 1 - 0.5 * np.abs(xpt - 2)
    lwidths = (1 + xpt) ** 2
    plt.scatter(xpt, ypt, s=lwidths, c=xpt, cmap='hsv')

    plt.savefig('ch10_4.png', dpi=300)
    plt.show()


def ch10_5():
    xpt = np.linspace(0, 5, 500)
    ypt = 1 - 0.5 * np.abs(xpt - 2)
    lwidths = (1 + xpt) ** 2
    plt.scatter(xpt, ypt, s=lwidths, c=ypt, cmap='hsv')

    plt.savefig('ch10_5.png', dpi=300)
    plt.show()


def ch10_6():
    """列出色彩映射图的内容"""

    def plot_color_gradients(cmap_list, cmap_names):
        # 建立图表，调整图表高度
        nrows = len(cmap_names)
        width = 6.5
        height = (nrows + 1) * 0.28
        fig, axs = plt.subplots(nrows=nrows, figsize=(width, height))
        fig.subplots_adjust(left=0.2, right=0.95, top=0.75, bottom=0.1)
        axs[0].set_title(cmap_list + ' colormaps', fontsize=14)

        # 绘制色彩映射图和此图的名称
        for ax, cmap_name in zip(axs, cmap_names):
            ax.imshow(colorbar, aspect='auto', cmap=cmap_name)
            # 更改坐标轴为ax，文字因为是靠右对齐，所以文字 从-0.02开始
            # 同时文字垂直居中对齐
            ax.text(-0.02, 0.5, cmap_name, va='center', ha='right', fontsize=10, transform=ax.transAxes)
        # 关闭坐标轴标记
        for ax in axs:
            ax.set_axis_off()

    # 主程序开始
    cmaps = [
        ('Sequential', [
            'Greys', 'Purples', 'Blues', 'Greens', 'Oranges', 'Reds',
            'YlOrBr', 'YlOrRd', 'OrRd', 'PuRd', 'RdPu', 'BuPu',
            'GnBu', 'PuBu', 'YlGnBu', 'PuBuGn', 'BuGn', 'YlGn'
        ]
         ),
        ('Sequential(2)', [
            'binary', 'gist_yarg', 'gist_gray', 'gray', 'bone', 'pink',
            'spring', 'summer', 'autumn', 'winter', 'cool', 'Wistia',
            'hot', 'afmhot', 'gist_heat', 'copper']
         ),
        ('Perceptually Uniform Sequential', [
            'viridis', 'plasma', 'inferno', 'magma', 'cividis']
         ),
        ('Diverging', [
            'PiYG', 'PRGn', 'BrBG', 'PuOr', 'RdGy', 'RdBu', 'RdYlBu', 'RdYlGn', 'Spectral', 'coolwarm', 'bwr',
            'seismic']
         ),
        ('Cyclic', ['twilight', 'twilight_shifted', 'hsv']
         ),
        ('Qualitative', [
            'Pastel1', 'Pastel2', 'Paired', 'Accent', 'Dark2',
            'Set1', 'Set2', 'Set3', 'tab10', 'tab20', 'tab20b', 'tab20c']
         ),
        ('Miscellaneous', [
            'flag', 'prism', 'ocean', 'gist_earth', 'terrain', 'gist_stern',
            'gnuplot', 'gnuplot2', 'CMRmap', 'cubehelix', 'brg', 'gist_rainbow', 'rainbow', 'jet', 'turbo',
            'nipy_spectral', 'gist_ncar']
         )
    ]
    colorbar = np.linspace(0, 1, 256)
    colorbar = np.vstack((colorbar, colorbar))

    # cmap_list是色彩分类名称，cmap_name是类别内的名称
    for cmap_list, cmap_name in cmaps:
        plot_color_gradients(cmap_list, cmap_name)

    plt.savefig('ch10_6.png', dpi=300)
    plt.show()

def ch10_7():
    num=100
    while True:
        x=np.random.random(num)
        y=np.random.random(num)
        t=x
        plt.scatter(x, y, s=100,c=t, cmap='brg')

        plt.savefig('ch10_7.png', dpi=300)
        plt.show()
        yORn=input("是否继续？(y/n)")
        if yORn == 'n' or yORn == 'N':
            break

def ch10_8():
    """随机数的移动"""
    def loc(index):
        '''处理坐标的移动'''
        x_mov=np.random.choice([-3,3])
        xloc=x[index-1]+x_mov
        y_mov=np.random.choice([-5,-1,1,5])
        yloc=y[index-1]+y_mov
        x.append(xloc)
        y.append(yloc)

    num=10000
    x=[0]
    y=[0]
    while True:
        for i in range(1,num):
            loc(i)
        t=x
        plt.scatter(x, y, s=2,c=t, cmap='brg')
        plt.axis('off')
        plt.savefig('ch10_8.png', dpi=300)
        plt.show()
        yORn=input("是否继续(y/n)")
        if yORn == 'n' or yORn == 'N':
            break
        else:
            x[0]=x[num-1]
            y[0]=y[num-1]
            del x[1:]
            del y[1:]

def ch10_9():
    N=1000
    np.random.seed(10)
    x=np.random.normal(0, 1, N)
    y=np.random.normal(0, 1, N)
    color=x+y
    norm=plt.Normalize(vmin=-3, vmax=3)
    plt.scatter(x, y, s=60, c=color, cmap='Greens',norm=norm)
    plt.xlim(-3, 3)
    plt.xticks(())
    plt.ylim(-3, 3)
    plt.yticks(())
    plt.savefig('ch10_9.png', dpi=300)
    plt.show()

def ch10_10():
    N=1000
    np.random.seed(10)
    x=np.random.normal(0, 1, N)
    y=np.random.normal(0, 1, N)
    color=x+y
    norm=plt.Normalize(vmin=-3, vmax=3)
    plt.scatter(x, y, s=60, c=color, cmap='Greens',norm=norm,alpha=0.5)
    plt.xlim(-3, 3)
    plt.xticks(())
    plt.ylim(-3, 3)
    plt.yticks(())
    plt.savefig('ch10_10.png', dpi=300)
    plt.show()

def ch10_11():
    N=1000
    np.random.seed(10)
    x=np.random.normal(0, 1, N)
    y=np.random.normal(0, 1, N)
    color=x+y
    norm=plt.Normalize(vmin=-3, vmax=3)
    plt.scatter(x, y, s=60, c=color, cmap='jet',norm=norm,alpha=0.5)
    plt.xlim(-3, 3)
    plt.xticks(())
    plt.ylim(-3, 3)
    plt.yticks(())
    plt.savefig('ch10_11.png', dpi=300)
    plt.show()

def ch10_12():
    fig=plt.figure()
    np.random.seed(20)
    N=100
    r=2*np.random.rand(N)
    theta=2*np.pi*np.random.rand(N)
    area=150*r**2
    colors=theta
    plt.subplot(projection='polar')
    plt.scatter(theta, r, s=area, c=colors, cmap='rainbow',alpha=0.8)

    plt.savefig('ch10_12.png', dpi=300)
    plt.show()

def ch10_13():
    fig,axs=plt.subplots(nrows=2, ncols=2)
    x=np.linspace(0, 2*np.pi, 200)
    N=20
    for i in range(N):
        axs[0,0].plot(x,i*np.sin(x),color=plt.cm.hsv(i/N))
        axs[0,1].plot(x,i*np.sin(x),color=plt.cm.rainbow(i/N))
        axs[1,0].plot(x,i*np.sin(x),color=plt.cm.cool(i/N))
        axs[1,1].plot(x,i*np.sin(x),color=plt.cm.hot(i/N))
    axs[0,0].set_title('hsv')
    axs[0,1].set_title('rainbow')
    axs[1,0].set_title('cool')
    axs[1,1].set_title('hot')

    plt.tight_layout()
    plt.savefig('ch10_13.png', dpi=300)
    plt.show()





if __name__ == '__main__':
    # ch10_1()
    # ch10_2()
    # ch10_3()
    # ch10_4()
    # ch10_5()
    # ch10_6()
    # ch10_7()
    # ch10_8()
    # ch10_9()
    # ch10_10()
    # ch10_11()
    # ch10_12()
    ch10_13()







