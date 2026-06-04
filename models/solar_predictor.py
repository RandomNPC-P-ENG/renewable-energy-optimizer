"""Solar PV output prediction using Random Forest.
太阳能光伏输出预测（随机森林模型）
"""

import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score


class SolarPredictor:
    """Predict solar PV output based on weather features.
    基于天气特征预测太阳能光伏输出。
    
    Features / 输入特征:
    - temperature (°C) / 温度
    - humidity (%) / 湿度
    - cloud_cover (%) / 云量
    - solar_irradiance (W/m²) / 太阳辐照度
    - hour_of_day (0-23) / 一天中的小时
    - day_of_year (1-365) / 一年中的天数
    """

    def __init__(self, n_estimators=100, max_depth=10):
        self.model = RandomForestRegressor(
            n_estimators=n_estimators,
            max_depth=max_depth,
            random_state=42
        )
        self.is_trained = False

    def train(self, X, y):
        """Train the model / 训练模型
        
        Args:
            X: Feature matrix (n_samples, 6) / 特征矩阵
            y: Power output (W) / 功率输出（瓦特）
        """
        X_train, X_test, y_train, y_test = train_test_split(
            X, y, test_size=0.2, random_state=42
        )
        self.model.fit(X_train, y_train)
        self.is_trained = True

        y_pred = self.model.predict(X_test)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        r2 = r2_score(y_test, y_pred)
        print(f"Solar Model trained / 太阳能模型训练完成:")
        print(f"  RMSE: {rmse:.2f} W")
        print(f"  R² Score: {r2:.4f}")
        return {'rmse': rmse, 'r2': r2}

    def predict(self, features):
        """Predict output power / 预测输出功率"""
        if not self.is_trained:
            raise RuntimeError("Model not trained yet / 模型尚未训练")
        return self.model.predict(features)

    def feature_importance(self):
        """Get feature importance / 获取特征重要性"""
        names = ['temp', 'humidity', 'cloud', 'irradiance', 'hour', 'day']
        imp = self.model.feature_importances_
        return dict(zip(names, imp))
