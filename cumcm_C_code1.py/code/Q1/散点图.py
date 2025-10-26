import pandas as pd
import matplotlib.pyplot as plt
import os

def draw_scatter_plots():
    # 从当前文件（在 code 文件夹中）读取位于 data 文件夹中的 Excel 文件
    file_path = os.path.join('..', '..', 'data', 'Q1', '异常值处理C.xlsx')
    df = pd.read_excel(file_path, engine='openpyxl')

    # 使用相对路径打开 Excel 文件
    excel_file = pd.ExcelFile(file_path)

    # 读取 Excel 文件
    # file_path = r'E:\math_modeling\guosai\C题\异常值处理C.xlsx'
    # df = pd.read_excel(file_path)

    # 设置图片清晰度
    plt.rcParams['figure.dpi'] = 300

    # 设置 matplotlib 支持中文
    plt.rcParams['font.sans-serif'] = ['WenQuanYi Zen Hei']
    plt.rcParams['axes.unicode_minus'] = False

    # 创建一个包含两个子图的画布
    fig, axes = plt.subplots(1, 2, figsize=(12, 6))

    # 绘制孕周数与 Y 染色体浓度的散点图
    axes[0].scatter(df['孕周数'], df['Y染色体浓度'])
    axes[0].set_xlabel('孕周数')
    axes[0].set_ylabel('Y染色体浓度')
    axes[0].set_title('孕周数与 Y 染色体浓度的关系')

    # 绘制孕妇 BMI 与 Y 染色体浓度的散点图
    axes[1].scatter(df['孕妇BMI'], df['Y染色体浓度'])
    axes[1].set_xlabel('孕妇BMI')
    axes[1].set_ylabel('Y染色体浓度')
    axes[1].set_title('孕妇 BMI 与 Y 染色体浓度的关系')

    plt.tight_layout()
    plt.show()


if __name__ == "__main__":
    draw_scatter_plots()