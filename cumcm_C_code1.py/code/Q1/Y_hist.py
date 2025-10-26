# y_hist_png.py
from pyecharts.charts import Bar
from pyecharts.render import make_snapshot
from pyecharts import options as opts
import pandas as pd
from snapshot_selenium import snapshot
import os

# 1. 读数据

# 从当前文件（在 code 文件夹中）读取位于 data 文件夹中的 Excel 文件
file_path = os.path.join('..', '..', 'data', '附件.xlsx')
df = pd.read_excel(file_path, engine='openpyxl')

# 使用相对路径打开 Excel 文件
excel_file = pd.ExcelFile(file_path)

# file_path = r"E:\math_modeling\guosai\C题\附件.xlsx"
# df = pd.read_excel(file_path, engine='openpyxl')
data = df['Y染色体浓度'].dropna()

# 2. 计算直方图数据
counts, bins = pd.cut(data, bins=30, retbins=True)
hist_data = (
    counts.value_counts()
          .reindex(counts.cat.categories, fill_value=0)
          .values.tolist()
)
x_labels = [f'{bins[i]:.3f}' for i in range(len(bins)-1)]

# 3. 画图
bar = (
    Bar()
    .add_xaxis(x_labels)
    .add_yaxis("频数", hist_data)
    .set_global_opts(
        title_opts=opts.TitleOpts(title="Y染色体浓度 直方分布图"),
        xaxis_opts=opts.AxisOpts(name="Y染色体浓度"),
        yaxis_opts=opts.AxisOpts(name="频数"),
    )
)

# 4. 保存为 PNG
make_snapshot(snapshot, bar.render(), "Y_hist.png")
print('已生成 Y_hist.png')