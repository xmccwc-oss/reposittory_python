# ch28_1.py
import matplotlib.pyplot as plt

plt.rcParams["font.family"] = ["Microsoft JhengHei"]
fig, ax =plt.subplots()
data=[[100,300],                        # 定义单元格数据
      [400,600],
      [500,700]]
column_labels=["2023年", "2024年"]      # 定义字段标题  
c_colors = ['lightyellow'] * 2          # 定义栏标题颜色
row_labels=['亚洲','欧洲','美洲']       # 定义列标题  
r_colors = ['lightgreen'] * 3           # 定义列标题颜色
ax.table(cellText=data,                 # 建立表格
         colLabels=column_labels,
         colColours=c_colors,
         rowLabels=row_labels,
         rowColours=r_colors,
         loc="upper left")              # 从左边上方放置表格
ax.axis('off')
ax.set_title('深智软件销售表',fontsize=16,color='b')
plt.show()







