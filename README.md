# Renewable Energy Optimizer 🌱

Machine learning-based solar and wind energy output prediction and optimization system.

基于机器学习的太阳能和风能输出预测与优化系统。

---

## Features / 功能特性

- **Solar PV output prediction** — Random Forest model based on weather + time-series
  太阳能光伏输出预测 — 基于天气和时间序列的随机森林模型
- **Wind turbine output prediction** — Gradient Boosting with power curve modeling
  风力发电机输出预测 — 带功率曲线建模的梯度提升模型
- **Battery storage optimization** — Charge/discharge scheduling based on electricity prices
  电池储能优化 — 基于电价的充放电调度
- **Cost optimization** — Time-of-use tariff awareness
  成本优化 — 分时电价感知
- **Feature importance analysis** — Understand what drives energy production
  特征重要性分析 — 了解影响能源产出的因素

---

## Architecture / 架构

```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│  Weather API │     │  Historical  │     │  Grid Price  │
│  (OpenWeather)│     │  Data (CSV)  │     │  Signals     │
└──────┬───────┘     └──────┬───────┘     └──────┬───────┘
       │                    │                    │
       ▼                    ▼                    ▼
┌──────────────────────────────────────────────────────┐
│              Feature Engineering                      │
│   (temp, humidity, cloud, irradiance, wind, hour)    │
└──────────────────────┬───────────────────────────────┘
                       │
       ┌───────────────┼───────────────┐
       ▼               ▼               ▼
┌─────────────┐ ┌─────────────┐ ┌──────────────┐
│Solar Predict│ │Wind Predict │ │Battery Optim │
│(RandomForest)│ │(GBR Model) │ │(Schedule)    │
└─────────────┘ └─────────────┘ └──────────────┘
       │               │               │
       ▼               ▼               ▼
┌──────────────────────────────────────────────────────┐
│           Energy Mix Optimization                     │
│   (Minimize cost, maximize renewable usage)           │
└──────────────────────────────────────────────────────┘
```

---

## Project Structure / 项目结构

```
renewable-energy-optimizer/
├── models/
│   ├── solar_predictor.py     # Solar PV prediction / 光伏预测
│   ├── wind_predictor.py      # Wind prediction / 风力预测
│   └── battery_optimizer.py   # Battery optimization / 电池优化
├── data/
│   └── generate_sample.py     # Data generator / 数据生成器
├── utils/
│   └── metrics.py             # Evaluation metrics / 评估指标
├── examples/
│   └── solar_example.py       # Example usage / 使用示例
└── requirements.txt           # Python dependencies / Python 依赖
```

---

## Quick Start / 快速开始

```bash
# Install dependencies / 安装依赖
pip install -r requirements.txt

# Generate sample data / 生成样本数据
python data/generate_sample.py

# Run example / 运行示例
python examples/solar_example.py
```

### Usage / 使用方法

```python
from models.solar_predictor import SolarPredictor
from models.battery_optimizer import BatteryOptimizer

# Train solar model / 训练太阳能模型
predictor = SolarPredictor(n_estimators=100)
predictor.train(X_train, y_train)
power = predictor.predict(weather_features)

# Optimize battery schedule / 优化电池调度
optimizer = BatteryOptimizer(capacity_kwh=10.0)
schedule = optimizer.optimize(prices, solar_gen, load_demand, horizon=24)
savings = optimizer.calculate_savings(schedule, prices, load_demand, solar_gen)
```

---

## License / 许可证
MIT License

## Author / 作者
Isaac — Diploma in Electronic Engineering, TAR UMT

Built with ❤️ for sustainable energy optimization
用 ❤️ 构建，用于可持续能源优化
