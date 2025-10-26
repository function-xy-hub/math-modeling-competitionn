import pandas as pd
import os

# Load the datasets
can_use_mean_file = os.path.join('..', '..', 'data', 'Q2','can_use_mean.xlsx')# r"E:\math_modeling\guosai\C题\can_use_mean.xlsx"  # Replace with the path of your can_use_mean file
no_interpolation_file = os.path.join('..', '..', 'data', 'Q2','无法插值.xlsx')# r"E:\math_modeling\guosai\C题\无法插值.xlsx"  # Replace with the path of your no_interpolation file

can_use_mean_data = pd.read_excel(can_use_mean_file)
no_interpolation_data = pd.read_excel(no_interpolation_file)

# Merge the 'can_use_mean' information with '无法插值' data on '孕妇代码'
merged_data = pd.merge(no_interpolation_data,
                       can_use_mean_data[['Unnamed: 0', 'Can Use Mean (X染色体浓度)', 'Can Use Mean (孕妇BMI)']],
                       left_on='孕妇代码', right_on='Unnamed: 0', how='left')


# Define a function to process each group of the same '孕妇代码'
def process_group(group):
    # Check if the 'Can Use Mean' column is True or False
    can_use_mean_x = group['Can Use Mean (X染色体浓度)'].iloc[0] == 1
    can_use_mean_bmi = group['Can Use Mean (孕妇BMI)'].iloc[0] == 1

    # If True, calculate the mean for X染色体浓度 and 孕妇BMI
    if can_use_mean_x and can_use_mean_bmi:
        x_mean = group['X染色体浓度'].mean()
        bmi_mean = group['孕妇BMI'].mean()
        return pd.Series({'孕妇代码': group['孕妇代码'].iloc[0], 'X染色体浓度': x_mean, '孕妇BMI': bmi_mean})

    # If False, select the row with the Y染色体浓度 closest to 0.04
    else:
        closest_row = group.loc[(group['Y染色体浓度'] - 0.04).abs().idxmin()]
        return pd.Series({'孕妇代码': group['孕妇代码'].iloc[0],
                          'X染色体浓度': closest_row['X染色体浓度'],
                          '孕妇BMI': closest_row['孕妇BMI']})


# Apply the function to each group of the same '孕妇代码'
processed_data = merged_data.groupby('孕妇代码').apply(process_group).reset_index(drop=True)

# Save the processed data to a new Excel file
processed_file_path = os.path.join('..', '..', 'data', 'output','processed_data.xlsx')# 'processed_data.xlsx'  # Replace with your desired output file path
processed_data.to_excel(processed_file_path, index=False)

# Provide the file path for downloading
print(f"Processed data saved to: {processed_file_path}")
