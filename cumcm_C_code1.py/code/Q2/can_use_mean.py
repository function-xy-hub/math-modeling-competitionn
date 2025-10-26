import pandas as pd
import os

# 从当前文件（在 code 文件夹中）读取位于 data 文件夹中的 Excel 文件
file_path = os.path.join('..', '..', 'data', 'Q2','标准差&IQR.xlsx')
data = pd.read_excel(file_path)

# 使用相对路径打开 Excel 文件
excel_file = pd.ExcelFile(file_path)

# Load the data from the provided Excel file
# file_path = r"E:\math_modeling\guosai\C题\标准差&IQR.xlsx"  # Replace with your file path
# data = pd.read_excel(file_path)

# Define the thresholds for standard deviation and IQR
std_threshold = 0.02  # Example threshold for standard deviation (can be adjusted)
iqr_threshold = 0.05  # Example threshold for IQR (can be adjusted)

# Calculate the standard deviation and IQR for each '孕妇代码' (grouping by pregnant woman ID)
std_iqr_values = data.groupby('孕妇代码')[['X染色体浓度', '孕妇BMI']].agg(['std', lambda x: x.quantile(0.75) - x.quantile(0.25)])

# Determine if mean can be used based on standard deviation and IQR thresholds
std_iqr_values['Can Use Mean (X染色体浓度)'] = std_iqr_values[('X染色体浓度', 'std')] < std_threshold
std_iqr_values['Can Use Mean (孕妇BMI)'] = std_iqr_values[('孕妇BMI', 'std')] < std_threshold

# Save the results to an Excel file
output_file_path = os.path.join('..', '..', 'data', 'output','can_use_mean.xlsx')
# output_file_path = r"E:\math_modeling\guosai\C题"  # Replace with your desired output file path
std_iqr_values.to_excel(output_file_path)
