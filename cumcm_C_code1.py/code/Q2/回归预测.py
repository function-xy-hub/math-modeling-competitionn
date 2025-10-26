import pandas as pd
from scipy.optimize import fsolve
import os

# 从当前文件（在 code 文件夹中）读取位于 data 文件夹中的 Excel 文件
file_path = os.path.join('..', '..', 'data', 'Q2','processed_data.xlsx')
# df = pd.read_excel(file_path, sheet_name='原始数据')

# 使用相对路径打开 Excel 文件
excel_file = pd.ExcelFile(file_path)

# Load the processed data containing BMI and X染色体浓度
# file_path = r"E:\math_modeling\guosai\C题\processed_data.xlsx"  # Replace with the path of your processed data file
processed_data = pd.read_excel(file_path)

# Define the regression equation for calculating 孕周数
def regression_equation_for_gestational_age(gestational_age, bmi, x_chromosome_concentration):
    Y染色体浓度 = 0.04  # Set Y染色体浓度 = 4%
    return (0.0641 - 0.0107 * gestational_age - 0.00026 * bmi + 0.1379 * x_chromosome_concentration
            - 0.0027 * gestational_age**2 + 0.0034 * gestational_age * bmi + 0.1976 * gestational_age * x_chromosome_concentration
            - 0.0023 * bmi**2 - 0.0606 * bmi * x_chromosome_concentration + 1.8755 * x_chromosome_concentration**2 - Y染色体浓度)

# Function to calculate the gestational age for each pregnant woman without bounding
def calculate_gestational_age_no_limit(row):
    # Use fsolve to find the root of the equation (i.e., where the equation equals 0)
    result = fsolve(regression_equation_for_gestational_age, x0=12, args=(row['孕妇BMI'], row['X染色体浓度']))  # Initial guess for 孕周数 = 12
    return result[0]  # Return the result without any bounding

# Apply the updated function to calculate the gestational age for each pregnant woman
processed_data['孕周数'] = processed_data.apply(calculate_gestational_age_no_limit, axis=1)

# Create a new dataframe with only '孕妇代码' and '孕周数'
gestational_age_result_no_limit = processed_data[['孕妇代码', '孕周数']]

# Save the results to a new Excel file
gestational_age_result_file_path_no_limit = os.path.join('..', '..', 'data', 'output','gestational_age_predicted.xlsx') # Replace with your desired output file path
gestational_age_result_no_limit.to_excel(gestational_age_result_file_path_no_limit, index=False)

# Provide the file path for downloading
print(f"Processed data saved to: {gestational_age_result_file_path_no_limit}")

