import pandas as pd
import os

# 读取原始Excel文件
input_file = os.path.join('..', '..', 'data', 'Q4','过采样.xlsx')# r"E:\math_modeling\guosai\C题\Q4\过采样.xlsx"  # 确保文件在同一目录或提供完整路径
output_file = os.path.join('..', '..', 'data', 'output','过采样_转换.xlsx')# r"E:\math_modeling\guosai\C题\Q4\过采样_转换.xlsx"

# 加载数据
df = pd.read_excel(input_file)

# 替换“是否异常”列中的“是”和“否”
df['是否异常'] = df['是否异常'].replace({'是': 1, '否': 0})

# 保存为新的Excel文件
df.to_excel(output_file, index=False, engine='openpyxl')

print(f"转换完成，新文件已保存为：{output_file}")