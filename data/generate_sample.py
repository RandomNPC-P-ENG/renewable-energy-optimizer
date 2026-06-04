"""Generate synthetic weather and energy data.
生成合成天气和能源数据
"""

import numpy as np
import csv


def generate_solar_data(n_days=365, output_file='solar_data.csv'):
    """Generate synthetic solar PV data / 生成合成太阳能光伏数据"""
    np.random.seed(42)
    data = []
    
    for day in range(n_days):
        for hour in range(24):
            # Solar irradiance curve / 太阳辐照度曲线
            solar_angle = max(0, np.sin(np.pi * (hour - 6) / 12)) if 6 <= hour <= 18 else 0
            irradiance = 1000 * solar_angle * (0.7 + 0.3 * np.random.random())
            
            # Temperature / 温度
            temp = 25 + 10 * np.sin(2 * np.pi * day / 365) + 5 * np.sin(np.pi * (hour - 6) / 12)
            temp += np.random.normal(0, 2)
            
            # Humidity / 湿度
            humidity = 60 + 20 * np.random.random()
            
            # Cloud cover / 云量
            cloud = max(0, min(100, 30 + 40 * np.random.random()))
            
            # Power output / 功率输出 (5kW system)
            power = 5000 * (irradiance / 1000) * (1 - 0.004 * max(0, temp - 25)) * (1 - cloud / 200)
            power = max(0, power + np.random.normal(0, 100))
            
            data.append([day, hour, temp, humidity, cloud, irradiance, power])
    
    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['day', 'hour', 'temperature', 'humidity', 'cloud_cover', 'irradiance', 'power_w'])
        writer.writerows(data)
    
    print(f"Generated {len(data)} data points → {output_file}")
    print(f"  Days: {n_days} / 天数")
    print(f"  Max power: {max(d[6] for d in data):.0f}W")
    return data


def generate_wind_data(n_days=365, output_file='wind_data.csv'):
    """Generate synthetic wind data / 生成合成风力数据"""
    np.random.seed(42)
    data = []
    
    for day in range(n_days):
        for hour in range(24):
            wind_speed = max(0, 5 + 3 * np.sin(2 * np.pi * day / 365) + np.random.normal(0, 3))
            wind_dir = np.random.uniform(0, 360)
            temp = 20 + 10 * np.sin(2 * np.pi * day / 365)
            pressure = 1013 + np.random.normal(0, 5)
            
            # Simplified power curve / 简化功率曲线
            if wind_speed < 3:
                power = 0
            elif wind_speed > 25:
                power = 0
            elif wind_speed > 12:
                power = 5000
            else:
                power = 5000 * ((wind_speed - 3) / 9) ** 3
            power += np.random.normal(0, 200)
            power = max(0, power)
            
            data.append([day, hour, wind_speed, wind_dir, temp, pressure, power])
    
    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['day', 'hour', 'wind_speed', 'wind_direction', 'temperature', 'pressure', 'power_w'])
        writer.writerows(data)
    
    print(f"Generated {len(data)} wind data points → {output_file}")


if __name__ == '__main__':
    generate_solar_data()
    generate_wind_data()
