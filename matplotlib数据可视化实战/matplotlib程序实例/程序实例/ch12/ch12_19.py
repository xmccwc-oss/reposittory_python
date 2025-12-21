# ch12_19.py
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
farmers = ["张三","李四","大成","陈王", "李晓.","林边"]
fruits = ["释迦","西红柿","菠萝","莲雾","香蕉","番石榴"]
# 建立收成表
harvest = np.array([[0.3, 2.1, 1.8, 3.5, 0.0, 2.0],
                    [2.1, 0.0, 3.0, 1.0, 2.3, 0.0],
                    [1.2, 2.6, 1.8, 4.1, 0.5, 3.6],
                    [0.5, 0.2, 0.7, 0.0, 2.3, 0.0],
                    [0.6, 1.5, 0.0, 2.1, 2.0, 4.2],
                    [0.3, 2.2, 0.0, 1.3, 0.0, 1.5]])

fig, ax = plt.subplots()
im = ax.imshow(harvest,cmap='YlGn')
ax.figure.colorbar(im, ax=ax)
# 依据农夫姓名建立 x 轴刻度标记和刻度标签
ax.set_xticks(np.arange(len(farmers)))
ax.set_xticklabels(farmers)
# 依据水果名称建立 y 轴刻度标记和刻度标签
ax.set_yticks(np.arange(len(fruits)))
ax.set_yticklabels(fruits)
# 炫转 x 轴刻度标签
plt.setp(ax.get_xticklabels(), rotation=45)
# 使用双层循环注记收成数量
for i in range(len(fruits)):
    for j in range(len(farmers)):
        if harvest[i,j] < 3.0:
            text = ax.text(j, i, harvest[i,j],
                           ha="center", va="center", color="b")
        else:
            text = ax.text(j, i, harvest[i,j],
                           ha="center", va="center", color="w")
ax.set_title("农夫收成(吨 / 年)",fontsize=18)
ax.set_xlabel("姓名")
ax.set_ylabel("水果")
fig.tight_layout()
plt.show()



      
