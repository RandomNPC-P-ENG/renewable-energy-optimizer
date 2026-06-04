"""Battery storage charge/discharge optimization.
电池储能充放电优化
"""

import numpy as np


class BatteryOptimizer:
    """Optimize battery charge/discharge schedule based on energy prices.
    基于电价优化电池充放电计划。
    
    Args:
        capacity_kwh: Battery capacity (kWh) / 电池容量
        max_charge_kw: Max charge rate (kW) / 最大充电功率
        max_discharge_kw: Max discharge rate (kW) / 最大放电功率
        efficiency: Round-trip efficiency / 往返效率
        soc_min: Min state of charge / 最低荷电状态
        soc_max: Max state of charge / 最高荷电状态
    """

    def __init__(self, capacity_kwh=10.0, max_charge_kw=5.0,
                 max_discharge_kw=5.0, efficiency=0.90, soc_min=0.1, soc_max=0.9):
        self.capacity = capacity_kwh
        self.max_charge = max_charge_kw
        self.max_discharge = max_discharge_kw
        self.efficiency = efficiency
        self.soc_min = soc_min
        self.soc_max = soc_max

    def optimize(self, prices, solar_gen, load_demand, horizon=24):
        """Optimize schedule for next N hours.
        优化未来N小时的充放电计划。
        
        Args:
            prices: Hourly electricity prices ($/kWh) / 分时电价
            solar_gen: Hourly solar generation (kW) / 太阳能发电量
            load_demand: Hourly load demand (kW) / 负荷需求
            horizon: Optimization horizon (hours) / 优化时间窗口
        
        Returns:
            dict with charge/discharge schedule / 充放电计划
        """
        schedule = []
        soc = 0.5  # Start at 50% / 初始50%

        for h in range(horizon):
            net = solar_gen[h] - load_demand[h]
            price = prices[h]

            if net > 0 and soc < self.soc_max:
                # Surplus energy → charge / 多余能量→充电
                charge = min(net, self.max_charge, (self.soc_max - soc) * self.capacity)
                soc += charge * self.efficiency / self.capacity
                schedule.append({'hour': h, 'action': 'charge', 'power': charge, 'soc': soc})
            elif net < 0 and soc > self.soc_min and price > np.median(prices):
                # Deficit + high price → discharge / 缺电+高电价→放电
                discharge = min(abs(net), self.max_discharge, (soc - self.soc_min) * self.capacity)
                soc -= discharge / self.efficiency / self.capacity
                schedule.append({'hour': h, 'action': 'discharge', 'power': discharge, 'soc': soc})
            else:
                schedule.append({'hour': h, 'action': 'idle', 'power': 0, 'soc': soc})

        return schedule

    def calculate_savings(self, schedule, prices, load_demand, solar_gen):
        """Calculate cost savings from optimization / 计算优化节省的成本"""
        optimized_cost = 0
        baseline_cost = 0
        for h in range(len(prices)):
            baseline_cost += load_demand[h] * prices[h]
            net = load_demand[h] - solar_gen[h]
            if schedule[h]['action'] == 'discharge':
                net -= schedule[h]['power']
            elif schedule[h]['action'] == 'charge':
                net += schedule[h]['power']
            optimized_cost += max(net, 0) * prices[h]
        return baseline_cost - optimized_cost
