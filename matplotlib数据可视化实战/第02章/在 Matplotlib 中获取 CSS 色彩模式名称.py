import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
# import matplotlib.colors as mcolors
import numpy as np
plt.rcParams['font.sans-serif'] = ['Microsoft YaHei']
plt.rcParams['axes.unicode_minus'] = False

def get_css_color_names():
    """获取Matplotlib支持的所有CSS颜色名称"""
    # 获取CSS4颜色名称字典
    css_colors = mcolors.CSS4_COLORS

    # 将颜色名称转换为列表并排序
    color_names = sorted(css_colors.keys())

    return color_names



def visualize_css_colors(colors_per_row=10):
    """可视化CSS颜色及其名称"""
    # 获取CSS颜色
    css_colors = mcolors.CSS4_COLORS
    color_names = sorted(css_colors.keys())
    num_colors = len(color_names)

    # 计算需要的行数
    num_rows = (num_colors + colors_per_row - 1) // colors_per_row

    # 创建图形
    fig, ax = plt.subplots(figsize=(15, num_rows * 0.8))

    # 创建颜色条
    y_positions = np.arange(num_colors)
    colors = [css_colors[name] for name in color_names]

    # 绘制颜色条
    for i, (name, color) in enumerate(zip(color_names, colors)):
        row = i // colors_per_row
        col = i % colors_per_row

        # 绘制颜色矩形
        rect = plt.Rectangle((col, num_rows - row - 1), 0.8, 0.8,
                             facecolor=color, edgecolor='black', linewidth=0.5)
        ax.add_patch(rect)

        # 添加颜色名称
        ax.text(col + 0.4, num_rows - row - 0.6, name,
                ha='center', va='center', fontsize=8,
                bbox=dict(facecolor='white', alpha=0.7, boxstyle='round,pad=0.1'))

    # 设置图形属性
    ax.set_xlim(0, colors_per_row)
    ax.set_ylim(0, num_rows)
    ax.set_aspect('equal')
    ax.axis('off')
    ax.set_title('Matplotlib支持的CSS颜色名称', fontsize=16, pad=20)

    plt.tight_layout()
    plt.savefig('css_colors_visualization.png', dpi=300, bbox_inches='tight')
    plt.show()


# 使用示例
if __name__ == "__main__":
    # 获取并打印CSS颜色名称
    css_colors = get_css_color_names()
    print(f"总计 {len(css_colors)} 个CSS颜色名称可用")

    # 可视化CSS颜色（可选）
    visualize_css_colors(colors_per_row=12)



# 使用示例
if __name__ == "__main__":
    # 获取所有CSS颜色名称
    css_colors = get_css_color_names()

    # 打印颜色名称数量
    print(f"Matplotlib支持的CSS颜色名称数量: {len(css_colors)}")

    # 打印前20个颜色名称作为示例
    print("\n前20个CSS颜色名称:")
    for i, color in enumerate(css_colors[:20]):
        print(f"{i + 1:2d}. {color}")

    # 打印最后20个颜色名称作为示例
    print("\n最后20个CSS颜色名称:")
    for i, color in enumerate(css_colors[-20:]):
        print(f"{i + 1:2d}. {color}")


    # 使用示例
    # 获取并打印CSS颜色名称
    css_colors = get_css_color_names()
    print(f"总计 {len(css_colors)} 个CSS颜色名称可用")

    # 可视化CSS颜色（可选）
    visualize_css_colors(colors_per_row=12)
