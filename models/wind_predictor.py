"""Wind turbine output prediction.
风力发电机输出预测
"""

import numpy as np
from sklearn.ensemble import GradientBoostingRegressor


class WindPredictor:
    """Predict wind turbine output based on wind conditions.
    基于风力条件预测风力发电机输出。
    
    Features / 输入特征:
    - wind_speed (m/s) / 风速
    - wind_direction (degrees) / 风向
    - air_density (kg/m³) / 空气密度
    - temperature (°C) / 温度
    - pressure (hPa) / 气压
    """

    def __init__(self, rated_power=5000):
        self.model = GradientBoostingRegressor(
            n_estimators=100,
            max_depth=5,
            random_state=42
        )
        self.rated_power = rated_power  # Watts / 瓦特
        self.cut_in_speed = 3.0    # m/s / 切入风速
        self.rated_speed = 12.0    # m/s / 额定风速
        self.cut_out_speed = 25.0  # m/s / 切出风速
        self.is_trained = False

    def theoretical_curve(self, wind_speed):
        """Theoretical power curve / 理论功率曲线
        P = 0.5 * ρ * A * Cp * v³
        """
        if wind_speed < self.cut_in_speed:
            return 0.0
        elif wind_speed > self.cut_out_speed:
            return 0.0
        elif wind_speed >= self.rated_speed:
            return self.rated_power
        else:
            # Cubic interpolation / 三次插值
            ratio = (wind_speed - self.cut_in_speed) / (self.rated_speed - self.cut_in_speed)
            return self.rated_power * ratio ** 3

    def train(self, X, y):
        """Train the ML model / 训练机器学习模型"""
        from sklearn.model_selection import train_test_split
        from sklearn.metrics import mean_squared_error
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        self.model.fit(X_train, y_train)
        self.is_trained = True
        y_pred = self.model.predict(X_test)
        rmse = np.sqrt(mean_squared_error(y_test, y_pred))
        print(f"Wind Model trained / 风力模型训练完成: RMSE={rmse:.2f}W")
        return {'rmse': rmse}

    def predict(self, features):
        """Predict power output / 预测功率输出"""
        if not self.is_trained:
            raise RuntimeError("Model not trained / 模型未训练")
        return np.clip(self.model.predict(features), 0, self.rated_power)
