import pandas as pd
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import accuracy_score, classification_report
import os

# 1. 加载数据
file_path = os.path.join('..', '..', 'data', 'Q4','q4过采样.xlsx')# r'E:\math_modeling\guosai\C题\Q4\q4过采样.xlsx'
data = pd.read_excel(file_path)

# 2. 查看数据的前几行，确保加载正确
print(data.head())

# 3. 选择特征和目标变量
X = data[['年龄', '18号染色体的GC含量', 'X染色体浓度', '13号染色体的GC含量', '21号染色体的GC含量', 'GC含量']]
y = data['染色体的非整倍体']  # 目标变量

# 4. 数据预处理
# 标准化特征
scaler = StandardScaler()
X_scaled = scaler.fit_transform(X)

# 5. 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X_scaled, y, test_size=0.3, random_state=42)

# 6. XGBoost模型训练
xgb_model = XGBClassifier(random_state=42, scale_pos_weight=10)  # scale_pos_weight调整类别权重
xgb_model.fit(X_train, y_train)

# 7. XGBoost模型预测
y_pred = xgb_model.predict(X_test)

# 8. 模型评估：XGBoost
print("XGBoost Model Evaluation:")
print(f"Accuracy: {accuracy_score(y_test, y_pred)}")
print(classification_report(y_test, y_pred))
