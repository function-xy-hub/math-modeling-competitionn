import pandas as pd
import os

def convert_male_gestation_to_mixed_fraction():
    # 原始文件路径与新文件保存路径（根据实际路径调整，r前缀处理Windows路径转义）


    # 从当前文件（在 code 文件夹中）读取位于 data 文件夹中的 Excel 文件
    original_file = os.path.join('..', '..', 'data', '附件.xlsx')
    df = pd.read_excel(original_file, sheet_name='男胎检测数据')

    # 使用相对路径打开 Excel 文件
    excel_file = pd.ExcelFile(original_file)

    # original_file = r"E:\math_modeling\guosai\C题\附件.xlsx"
    new_file = os.path.join('..', '..', 'data', 'output', 'weektransform.xlsx')
    # 1. 读取原始Excel中所有工作表，保留非男胎sheet的原始数据
    excel_reader = pd.ExcelFile(original_file)
    all_sheets = {}  # 存储所有工作表数据的字典
    # 遍历所有工作表，先读取并保存原始数据
    for sheet_name in excel_reader.sheet_names:
        all_sheets[sheet_name] = pd.read_excel(original_file, sheet_name=sheet_name)
    # 2. 定义检测孕周转带分数的函数
    def week_to_mixed(week_str):
        if not isinstance(week_str, str):
            return week_str
        if 'w' in week_str.lower():
            parts = week_str.lower().split('w')
            week_int = int(parts[0])
            if '+' in parts[1]:
                day_int = int(parts[1].split('+')[1])
                fraction = day_int / 7
                return f"{week_int}又{fraction:.2f}"
            else:
                return f"{week_int}又0.00"
        else:
            try:
                return int(week_str)
            except ValueError:
                return week_str


    # 3. 仅处理"男胎检测数据"工作表的检测孕周列
    if "男胎检测数据" in all_sheets:
        male_df = all_sheets["男胎检测数据"]
        # 检查是否存在"检测孕周"列，避免列名错误
        if "检测孕周" in male_df.columns:
            # 新增转换后的带分数列，不修改原始列
            male_df["检测孕周（带分数形式）"] = male_df["检测孕周"].apply(week_to_mixed)
            all_sheets["男胎检测数据"] = male_df  # 更新字典中的男胎数据
            print("男胎检测数据的检测孕周转换完成")
        else:
            print("警告：男胎检测数据工作表中未找到'检测孕周'列")
    else:
        print("警告：Excel文件中未找到'男胎检测数据'工作表")
    # 4. 将所有工作表（含转换后的男胎数据）写入新Excel文件
    with pd.ExcelWriter(new_file, engine="openpyxl") as writer:
        for sheet_name, sheet_data in all_sheets.items():
            sheet_data.to_excel(writer, sheet_name=sheet_name, index=False)
    print(f"新文件已生成：{new_file}")
    print("提示：仅'男胎检测数据'工作表新增了'检测孕周（带分数形式）'列，其他工作表保持原始数据")


# 执行转换函数
if __name__ == "__main__":
    convert_male_gestation_to_mixed_fraction()