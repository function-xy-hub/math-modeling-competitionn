import pandas as pd
from sklearn.preprocessing import PolynomialFeatures
from sklearn.linear_model import LinearRegression
from sklearn.metrics import r2_score
import statsmodels.api as sm
import numpy as np
import os

# 从当前文件（在 code 文件夹中）读取位于 data 文件夹中的 Excel 文件
file_path = os.path.join('..', '..', 'data', 'Q1','异常值处理C.xlsx')

# 使用相对路径打开 Excel 文件
excel_file = pd.ExcelFile(file_path)

# 获取指定工作表中的数据
df = excel_file.parse('原始数据')

# 定义自变量和因变量
X = df[['孕周数', '孕妇BMI', 'X染色体浓度']]
y = df['Y染色体浓度']

# 生成多项式特征
poly = PolynomialFeatures(degree=2)
X_poly = poly.fit_transform(X)

# 创建并拟合线性回归模型
model = LinearRegression()
model.fit(X_poly, y)

# 计算 R²
y_pred = model.predict(X_poly)
r2 = r2_score(y, y_pred)

# 计算 p 值
X_poly = sm.add_constant(X_poly)
est = sm.OLS(y, X_poly).fit()

# 输出结果
# 输出回归方程
print('回归方程: Y =', model.intercept_, end='')
for i, coef in enumerate(model.coef_[1:]):
    print(' +', coef, '*', poly.get_feature_names_out()[i + 1], end='')
print()

# 输出 R²
print('R²:', r2)

# 输出系数 p 值
print('系数 p 值:')
print(est.pvalues)