import pandas as pd
import os

# 读取数据
file_path = os.path.join('..', '..', 'data', 'Q3','q3分组排序.xlsx')# r"E:\math_modeling\guosai\C题\Q3\q3分组排序.xlsx"
data = pd.read_excel(file_path)

# 查看数据的前几行，确认“分组序号”和“Y染色体浓度”列是否存在
print(data.head())

# 计算每个分组中Y染色体浓度大于等于4%的比例
grouped = data.groupby('分组序号')

# 定义一个函数来计算每个组的达标比例
def calculate_proportion(group):
    proportion = (group['Y染色体浓度'] >= 0.04).mean()  # 计算Y染色体浓度大于等于4%的比例
    return proportion

# 应用函数并返回每个分组的比例
group_proportions = grouped.apply(calculate_proportion)

# 打印每个分组的Y染色体浓度达标比例
print(group_proportions)
