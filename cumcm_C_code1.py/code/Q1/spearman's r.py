import pandas as pd
import numpy as np
from scipy.stats import spearmanr
import os

# 从当前文件（在 code 文件夹中）读取位于 data 文件夹中的 Excel 文件
file_path = os.path.join('..', '..', 'data', 'Q1','异常值处理C.xlsx')
df = pd.read_excel(file_path, sheet_name='原始数据')

# 使用相对路径打开 Excel 文件
excel_file = pd.ExcelFile(file_path)

# 确定要分析的列范围（J列到AA列）
start_col = '孕周数'
end_col = '被过滤掉读段数的比例'

# 获取所有列的索引
all_columns = df.columns.tolist()
start_idx = all_columns.index(start_col)
end_idx = all_columns.index(end_col) + 1  # 包含结束列

# 提取需要分析的列
analysis_columns = all_columns[start_idx:end_idx]
target_column = 'Y染色体浓度'  # V列

# 确保目标列在DataFrame中
if target_column not in df.columns:
    raise ValueError(f"目标列 '{target_column}' 不在DataFrame中")

# 计算斯皮尔曼相关系数
results = []
for col in analysis_columns:
    # 移除缺失值
    valid_data = df[[col, target_column]].dropna()

    if len(valid_data) > 1:  # 确保有足够的数据点计算相关系数
        # 计算斯皮尔曼相关系数和p值
        corr, p_value = spearmanr(valid_data[col], valid_data[target_column])
        results.append({
            '列名': col,
            '斯皮尔曼相关系数': corr,
            'p值': p_value,
            '有效数据量': len(valid_data)
        })
    else:
        results.append({
            '列名': col,
            '斯皮尔曼相关系数': np.nan,
            'p值': np.nan,
            '有效数据量': len(valid_data)
        })

# 创建结果DataFrame
result_df = pd.DataFrame(results)

# 保存结果到新Excel文件
output_path = os.path.join(os.path.dirname(file_path), '斯皮尔曼相关系数结果.xlsx')
result_df.to_excel(output_path, index=False)

print(f"计算完成！结果已保存到: {output_path}")
print("\n各列与Y染色体浓度的斯皮尔曼相关系数:")
print(result_df[['列名', '斯皮尔曼相关系数', 'p值']])