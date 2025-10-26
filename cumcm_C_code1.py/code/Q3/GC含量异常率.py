import pandas as pd
import os


def calculate_gc_abnormal_rate(input_file_path, output_file_path):
    # 读取文件
    excel_file = pd.ExcelFile(input_file_path)

    # 获取所有表名
    sheet_names = excel_file.sheet_names
    sheet_names
    # 这里假设只有一个工作表，获取该工作表的数据
    df = excel_file.parse(sheet_names[0])

    # 定义判断 GC 含量是否异常的函数
    def is_gc_abnormal(gc_value):
        return not (0.4 <= gc_value <= 0.6)

    # 应用函数判断每行的 GC 含量是否异常
    df['GC_Abnormal'] = df['GC含量'].apply(is_gc_abnormal)

    # 按孕妇代码分组，计算每个孕妇的 GC 含量异常率和分组序号
    result = df.groupby('孕妇代码').agg(
        GC含量异常率=('GC_Abnormal', lambda x: x.sum() / len(x)),
        分组序号=('分组序号', 'first')
    ).reset_index()

    # 将结果保存为新的 Excel 文件
    result.to_excel(output_file_path, index=False)

# 使用示例
input_file_path = os.path.join('..', '..', 'data', 'Q3','q3分组排序.xlsx')# r"E:\math_modeling\guosai\C题\q3分组排序.xlsx"
output_file_path = os.path.join('..', '..', 'data', 'output','GC异常率.xlsx')# r"E:\math_modeling\guosai\C题\GC异常率1.xlsx"
# 调用函数
calculate_gc_abnormal_rate(input_file_path, output_file_path)