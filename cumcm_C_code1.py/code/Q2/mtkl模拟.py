import numpy as np
import pandas as pd

# 假设这些是从数据中计算的均值和标准差
mean_std_values_corrected = {
    '孕周数': {'mean': 16.74, 'std': 4.02},  # 这里给出的均值和标准差仅为示例
    '孕妇BMI': {'mean': 32.15, 'std': 2.60},  # 这里给出的均值和标准差仅为示例
    'Y染色体浓度': {'mean': 0.0781, 'std': 0.03097},
    'X染色体浓度': {'mean': 0.0575, 'std': 0.03805}
}

# 设置模拟次数
num_simulations = 1000

# 初始化列表存储每次模拟的最佳时间点
simulated_best_times = []

# 进行蒙特卡洛模拟
for _ in range(num_simulations):
    # 为每个变量模拟随机误差，基于均值和标准差
    simulated_data = {
        '孕周数': np.random.normal(loc=mean_std_values_corrected['孕周数']['mean'],
                                   scale=mean_std_values_corrected['孕周数']['std'], size=1)[0],
        '孕妇BMI': np.random.normal(loc=mean_std_values_corrected['孕妇BMI']['mean'],
                                    scale=mean_std_values_corrected['孕妇BMI']['std'], size=1)[0],
        'Y染色体浓度': np.random.normal(loc=mean_std_values_corrected['Y染色体浓度']['mean'],
                                        scale=mean_std_values_corrected['Y染色体浓度']['std'], size=1)[0],
        'X染色体浓度': np.random.normal(loc=mean_std_values_corrected['X染色体浓度']['mean'],
                                        scale=mean_std_values_corrected['X染色体浓度']['std'], size=1)[0]
    }

    # 基于模拟数据计算最佳NIPT时间点（这里只是一个示例计算，实际计算可能不同）
    simulated_best_time = 10 + (simulated_data['孕周数'] - mean_std_values_corrected['孕周数']['mean']) / \
                          mean_std_values_corrected['孕周数']['std']

    # 存储模拟得到的最佳时间点
    simulated_best_times.append(simulated_best_time)

# 将模拟结果转换为DataFrame，方便分析
simulated_best_times_df = pd.DataFrame(simulated_best_times, columns=['Simulated Best Time'])

# 输出模拟结果的统计描述
print(simulated_best_times_df.describe())

# 可选：将模拟结果保存为Excel文件
simulated_best_times_df.to_excel('simulated_best_times.xlsx', index=False)
