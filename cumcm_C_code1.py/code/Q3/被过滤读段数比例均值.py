import pandas as pd
import os

# 读取提供的 Excel 文件
file_path = os.path.join('..', '..', 'data', 'Q3','q3分组排序.xlsx')# r"E:\math_modeling\guosai\C题\q3分组排序.xlsx"
df = pd.read_excel(file_path)

# 查看数据结构，确认列名
print(df.columns)

# 假设表格中 "孕妇代码" 列名为 '孕妇代码'，被过滤掉读段数比例列为 '被过滤掉的读段数占总读段数的比例'
# 如果列名不同，请替换为实际列名
# 计算每个孕妇的被过滤掉读段数比例均值
grouped_df = df.groupby('孕妇代码')['被过滤掉读段数的比例'].mean().reset_index()

# 假设 "分组序号" 列已经存在于原数据中（或需要计算），此处我们根据分组序号合并回去
# 生成新的 DataFrame
final_df = pd.merge(grouped_df, df[['孕妇代码', '分组序号']].drop_duplicates(), on='孕妇代码', how='left')

# 保存为新的 Excel 文件
output_file = os.path.join('..', '..', 'data', 'output','被过滤掉读段数的比例均值.xlsx')# r"E:\math_modeling\guosai\C题\被过滤掉读段数的比例均值.xlsx"
final_df.to_excel(output_file, index=False)

print(f"新的表格已生成并保存为: {output_file}")
