import pandas as pd
import numpy as np
from scipy.stats import norm
import os

# 从当前文件（在 code 文件夹中）读取位于 data 文件夹中的 Excel 文件
file_path = os.path.join('..', '..', 'data', 'Q2','4BMI_groups_ave&std.xlsx')
# df = pd.read_excel(file_path, sheet_name='原始数据')

# 使用相对路径打开 Excel 文件
excel_file = pd.ExcelFile(file_path)

# Load the processed data containing BMI and X染色体浓度
# file_path = r"E:\math_modeling\guosai\C题\4BMI_groups_ave&std.xlsx"  # Replace with the path of your processed data file
processed_data = pd.read_excel(file_path)


# Define the accuracy risk function (R_accuracy)
def R_accuracy(T, mu_k, sigma_k):
    return 1 - norm.cdf(T, mu_k, sigma_k)


# Define the time risk function (R_time) with the modified max value of 1 for late stage
def R_time_modified(T):
    if T <= 12:
        return 0  # Early period, low risk
    elif 12 < T <= 27:
        return (T - 12) / (27 - 12)  # Middle period, gradually increasing risk
    else:
        return 1  # Late period, capped at 1 for max risk


# Define the total risk function using the modified R_time function
def total_risk_modified(T, w_accuracy, w_time, mu_k, sigma_k):
    R_accuracy_value = R_accuracy(T, mu_k, sigma_k)
    R_time_value = R_time_modified(T)
    return w_accuracy * R_accuracy_value + w_time * R_time_value


# Extract the data for the groups (mean and standard deviation)
group_data = processed_data[['均值', '标准差']].values

# Initialize the best results storage
best_risk_values_modified = []
best_times_modified = []

# Try different combinations of weights w_accuracy and w_time
weights_combinations_extended = [
    (0.1, 0.9),
    (0.2, 0.8),
    (0.3, 0.7),
    (0.4, 0.6),
    (0.5, 0.5),
    (0.6, 0.4),
    (0.7, 0.3),
    (0.8, 0.2),
    (0.9, 0.1)
]

# Iterate over each group and extended weight combination
for w_accuracy, w_time in weights_combinations_extended:
    risks_for_combination = []
    times_for_combination = []

    # Calculate the risk for each group with the modified R_time function
    for mu_k, sigma_k in group_data:
        # Define a range of time points for the optimization (T between 10 and 25)
        T_values = np.linspace(10, 25, 100)  # Using 100 time points for better resolution
        risks = [total_risk_modified(T, w_accuracy, w_time, mu_k, sigma_k) for T in T_values]

        # Get the minimum risk and corresponding time
        min_risk = min(risks)
        best_time = T_values[risks.index(min_risk)]

        risks_for_combination.append(min_risk)
        times_for_combination.append(best_time)

    # Store the best risk and time for this weight combination
    best_risk_values_modified.append(risks_for_combination)
    best_times_modified.append(times_for_combination)

# Create a DataFrame to store the extended results
results_df_extended = pd.DataFrame({
    'Weight Combination': [
        'w_accuracy=0.1, w_time=0.9',
        'w_accuracy=0.2, w_time=0.8',
        'w_accuracy=0.3, w_time=0.7',
        'w_accuracy=0.4, w_time=0.6',
        'w_accuracy=0.5, w_time=0.5',
        'w_accuracy=0.6, w_time=0.4',
        'w_accuracy=0.7, w_time=0.3',
        'w_accuracy=0.8, w_time=0.2',
        'w_accuracy=0.9, w_time=0.1',
    ],
    'Best Risk per Group': best_risk_values_modified,
    'Best Time per Group': best_times_modified
})

# Reformat the output to display all elements for Best Time per Group
# Convert the results to a more readable format by flattening the arrays
results_df_extended['Best Risk per Group'] = results_df_extended['Best Risk per Group'].apply(
    lambda x: ', '.join([f"{i:.9f}" for i in x]))
results_df_extended['Best Time per Group'] = results_df_extended['Best Time per Group'].apply(
    lambda x: ', '.join([f"{i:.2f}" for i in x]))

# Save the results to an Excel file
output_file_path = os.path.join('..', '..', 'data', 'output','risk_values_and_best_times2.xlsx')
# output_file_path = r"E:\math_modeling\guosai\C题\risk_values_and_best_times2.xlsx"  # Change the output file name as needed
results_df_extended.to_excel(output_file_path, index=False)

# Provide the file path for reference
print(f"Results saved to {output_file_path}")
