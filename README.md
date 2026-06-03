# Renewable Energy Optimizer 🌱

Machine learning-based solar and wind energy output prediction and optimization system.

## Features
- Solar PV output prediction (weather + time-series)
- Wind turbine output prediction
- Battery storage charge/discharge optimization
- Grid demand forecasting
- Optimal energy mix recommendation
- Cost optimization (time-of-use tariffs)
- Web dashboard with real-time predictions

## Architecture
```
┌──────────────┐     ┌──────────────┐     ┌──────────────┐
│  Weather API │     │  Historical  │     │  Grid Price  │
│  (OpenWeather)│     │  Data (CSV)  │     │  Signals     │
└──────┬───────┘     └──────┬───────┘     └──────┬───────┘
       └────────────┬───────┘                     │
                ┌───▼────┐                        │
                │Feature │                        │
                │Engine  │                        │
                └───┬────┘                        │
                ┌───▼─────────────────────────────▼──┐
                │         ML Prediction Engine        │
                │  ┌─────────┐  ┌─────────────────┐  │
                │  │ Solar   │  │  Wind           │  │
                │  │ Model   │  │  Model          │  │
                │  │ (LSTM)  │  │  (XGBoost)      │  │
                │  └─────────┘  └─────────────────┘  │
                └──────────────┬──────────────────────┘
                          ┌────▼────┐
                          │Optimizer│ (Linear Programming)
                          └────┬────┘
                          ┌────▼────┐
                          │Dashboard│
                          └─────────┘
```

## Tech Stack
- **ML**: Python (scikit-learn, LSTM with PyTorch)
- **Backend**: C++ for optimization engine
- **Frontend**: HTML/CSS/JS with Chart.js
- **Data**: CSV, JSON, REST API

## Skills Demonstrated
- Machine learning (time-series prediction)
- Renewable energy (solar irradiance, wind speed models)
- Optimization (linear programming, cost minimization)
- Python + C++ hybrid development

Built by Isaac © 2026
