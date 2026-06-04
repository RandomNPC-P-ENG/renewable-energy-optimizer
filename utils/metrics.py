"""Evaluation metrics for energy prediction models.
能源预测模型评估指标
"""

import numpy as np


def rmse(y_true, y_pred):
    """Root Mean Squared Error / 均方根误差"""
    return np.sqrt(np.mean((np.array(y_true) - np.array(y_pred)) ** 2))


def mae(y_true, y_pred):
    """Mean Absolute Error / 平均绝对误差"""
    return np.mean(np.abs(np.array(y_true) - np.array(y_pred)))


def mape(y_true, y_pred):
    """Mean Absolute Percentage Error / 平均绝对百分比误差"""
    y_true, y_pred = np.array(y_true), np.array(y_pred)
    mask = y_true != 0
    return np.mean(np.abs((y_true[mask] - y_pred[mask]) / y_true[mask])) * 100


def r2_score(y_true, y_pred):
    """R-squared score / R²决定系数"""
    ss_res = np.sum((np.array(y_true) - np.array(y_pred)) ** 2)
    ss_tot = np.sum((np.array(y_true) - np.mean(y_true)) ** 2)
    return 1 - ss_res / ss_tot if ss_tot > 0 else 0
