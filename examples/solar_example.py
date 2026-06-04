"""Solar prediction example / 太阳能预测示例"""

import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__)))

import numpy as np
from models.solar_predictor import SolarPredictor
from data.generate_sample import generate_solar_data

# Generate data / 生成数据
data = generate_solar_data(n_days=30, output_file='/tmp/solar_sample.csv')

# Prepare features / 准备特征
X = np.array([[d[2], d[3], d[4], d[5], d[1], d[0]] for d in data])  # temp, hum, cloud, irr, hour, day
y = np.array([d[6] for d in data])  # power

# Train and predict / 训练和预测
predictor = SolarPredictor(n_estimators=50)
metrics = predictor.train(X, y)

# Show feature importance / 显示特征重要性
print("\nFeature importance / 特征重要性:")
for name, imp in predictor.feature_importance().items():
    print(f"  {name}: {imp:.4f}")
