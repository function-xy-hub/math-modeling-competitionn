import pandas as pd
import os

# Load the data from the provided Excel file
file_path = os.path.join('..', '..', 'data', 'Q2','无法插值.xlsx')# r"E:\math_modeling\guosai\C题\无法插值.xlsx"  # Replace with your file path
data_exclude = pd.read_excel(file_path)

# Group the data by '孕妇代码' and calculate the standard deviation and IQR for X染色体浓度 and 孕妇BMI
std_iqr_values = data_exclude.groupby('孕妇代码')[['X染色体浓度', '孕妇BMI']].agg(['std', lambda x: x.quantile(0.75) - x.quantile(0.25)])

# Save the calculated values to a new Excel file
output_file_path = os.path.join('..', '..', 'data', 'output','无法插值.xlsx')# r"E:\math_modeling\guosai\C题"  # Replace with your desired output file path
std_iqr_values.to_excel(output_file_path)
