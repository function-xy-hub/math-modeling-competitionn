# y_box_png.py
from pyecharts.charts import Boxplot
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
data = df['Y染色体浓度'].dropna().tolist()

# 2. 画图
box = (
    Boxplot()
    .add_xaxis(['Y染色体浓度'])
    .add_yaxis('浓度', [data])
    .set_global_opts(
        title_opts=opts.TitleOpts(title="Y染色体浓度 箱线图"),
        yaxis_opts=opts.AxisOpts(name="浓度值"),
    )
)

# 3. 保存为 PNG
make_snapshot(snapshot, box.render(), "Y_box.png")
print('已生成 Y_box.png')