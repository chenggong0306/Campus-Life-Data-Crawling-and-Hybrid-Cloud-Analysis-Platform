from fastapi import APIRouter
from pydantic import BaseModel
from typing import List, Optional
import database
import math

router = APIRouter(tags=["Prediction"])


class PredictionPoint(BaseModel):
    date: str
    actual: Optional[int] = None
    predicted: int
    lower_bound: Optional[int] = None
    upper_bound: Optional[int] = None


class PredictionResponse(BaseModel):
    historical: List[PredictionPoint]
    forecast: List[PredictionPoint]
    trend: str  # "上升", "下降", "平稳"
    confidence: float
    method: str  # 预测方法
    data_source: str  # 数据来源


def polynomial_regression(x_data, y_data, degree=2):
    """多项式回归预测"""
    n = len(x_data)
    if n < 3:
        return None, None

    # 构建范德蒙矩阵
    X = [[x**d for d in range(degree + 1)] for x in x_data]

    # 使用最小二乘法求解系数
    # (X^T * X) * coeffs = X^T * y
    XtX = [[sum(X[k][i] * X[k][j] for k in range(n)) for j in range(degree + 1)] for i in range(degree + 1)]
    Xty = [sum(X[k][i] * y_data[k] for k in range(n)) for i in range(degree + 1)]

    # 高斯消元法求解
    try:
        for i in range(degree + 1):
            max_row = max(range(i, degree + 1), key=lambda r: abs(XtX[r][i]))
            XtX[i], XtX[max_row] = XtX[max_row], XtX[i]
            Xty[i], Xty[max_row] = Xty[max_row], Xty[i]

            for j in range(i + 1, degree + 1):
                factor = XtX[j][i] / XtX[i][i] if XtX[i][i] != 0 else 0
                for k in range(i, degree + 1):
                    XtX[j][k] -= factor * XtX[i][k]
                Xty[j] -= factor * Xty[i]

        coeffs = [0] * (degree + 1)
        for i in range(degree, -1, -1):
            coeffs[i] = Xty[i]
            for j in range(i + 1, degree + 1):
                coeffs[i] -= XtX[i][j] * coeffs[j]
            coeffs[i] /= XtX[i][i] if XtX[i][i] != 0 else 1

        # 计算R²
        y_mean = sum(y_data) / n
        ss_tot = sum((y - y_mean) ** 2 for y in y_data)
        y_pred = [sum(coeffs[d] * x**d for d in range(degree + 1)) for x in x_data]
        ss_res = sum((y_data[i] - y_pred[i]) ** 2 for i in range(n))
        r_squared = 1 - (ss_res / ss_tot) if ss_tot > 0 else 0

        return coeffs, max(0, min(1, r_squared))
    except:
        return None, None


def exponential_smoothing(data, alpha=0.3, beta=0.1):
    """Holt双参数指数平滑法"""
    if len(data) < 2:
        return data[-1] if data else 0, 0

    # 初始化
    level = data[0]
    trend = data[1] - data[0]

    for value in data[1:]:
        last_level = level
        level = alpha * value + (1 - alpha) * (level + trend)
        trend = beta * (level - last_level) + (1 - beta) * trend

    return level, trend


def seasonal_adjustment(month: str, base_value: float) -> float:
    """季节性调整（基于学期周期）"""
    month_num = int(month.split('-')[1]) if '-' in month else 1

    # 季节性因子（基于高校借阅规律）
    seasonal_factors = {
        1: 0.6,   # 寒假
        2: 0.5,   # 寒假
        3: 1.1,   # 开学
        4: 1.2,   # 学期中
        5: 1.15,  # 学期中
        6: 0.9,   # 期末考试
        7: 0.5,   # 暑假
        8: 0.4,   # 暑假
        9: 1.2,   # 开学
        10: 1.25, # 学期中
        11: 1.2,  # 学期中
        12: 0.85  # 期末考试
    }

    return base_value * seasonal_factors.get(month_num, 1.0)


@router.get("/prediction/borrow-trend", response_model=PredictionResponse)
async def get_borrow_prediction():
    """获取借阅趋势预测（使用真实历史数据 + 高级预测算法）"""

    # 尝试获取真实的借阅历史数据
    real_history = database.get_borrow_history_by_year()

    if real_history and len(real_history) >= 3:
        # 使用真实数据
        data_source = "真实借阅历史数据"
        years = [h["year"] for h in real_history]
        counts = [h["count"] for h in real_history]

        # 归一化年份用于回归
        min_year = min(years)
        x_data = [y - min_year for y in years]

        # 多项式回归
        coeffs, r_squared = polynomial_regression(x_data, counts, degree=2)

        if coeffs and r_squared > 0.5:
            method = "多项式回归 (二次)"
            confidence = r_squared

            # 预测未来3年
            forecast_data = []
            last_x = max(x_data)
            for i in range(1, 4):
                future_x = last_x + i
                predicted = sum(coeffs[d] * future_x**d for d in range(len(coeffs)))
                predicted = max(int(predicted), 0)

                # 计算置信区间（基于历史数据标准差）
                std_dev = math.sqrt(sum((counts[j] - sum(coeffs[d] * x_data[j]**d for d in range(len(coeffs))))**2 for j in range(len(counts))) / len(counts))
                margin = int(1.96 * std_dev)  # 95%置信区间

                forecast_data.append({
                    "date": str(min_year + last_x + i),
                    "actual": None,
                    "predicted": predicted,
                    "lower_bound": max(0, predicted - margin),
                    "upper_bound": predicted + margin
                })
        else:
            # 使用指数平滑
            method = "Holt指数平滑法"
            level, trend = exponential_smoothing(counts)
            confidence = 0.7

            forecast_data = []
            for i in range(1, 4):
                predicted = max(int(level + trend * i), 0)
                margin = int(predicted * 0.15)  # 15%误差范围
                forecast_data.append({
                    "date": str(max(years) + i),
                    "actual": None,
                    "predicted": predicted,
                    "lower_bound": max(0, predicted - margin),
                    "upper_bound": predicted + margin
                })

        # 历史数据点
        historical = [
            PredictionPoint(date=str(years[i]), actual=counts[i], predicted=counts[i])
            for i in range(len(years))
        ]

    else:
        # 使用模拟数据（当没有真实历史数据时）
        data_source = "模拟数据（建议运行爬虫获取真实数据）"
        method = "Holt指数平滑法 + 季节性调整"

        historical_data = [
            {"month": "2024-07", "count": 320},
            {"month": "2024-08", "count": 280},
            {"month": "2024-09", "count": 450},
            {"month": "2024-10", "count": 520},
            {"month": "2024-11", "count": 480},
            {"month": "2024-12", "count": 510},
        ]

        counts = [d["count"] for d in historical_data]
        level, trend = exponential_smoothing(counts)

        forecast_months = ["2025-01", "2025-02", "2025-03"]
        forecast_data = []

        for i, month in enumerate(forecast_months):
            base_predicted = level + trend * (i + 1)
            predicted = int(seasonal_adjustment(month, base_predicted))
            margin = int(predicted * 0.2)

            forecast_data.append({
                "date": month,
                "actual": None,
                "predicted": max(predicted, 50),
                "lower_bound": max(0, predicted - margin),
                "upper_bound": predicted + margin
            })

        historical = [
            PredictionPoint(date=d["month"], actual=d["count"], predicted=d["count"])
            for d in historical_data
        ]
        confidence = 0.65

    # 预测数据点
    forecast = [PredictionPoint(**d) for d in forecast_data]

    # 判断趋势
    if len(forecast) >= 2:
        growth_rate = (forecast[-1].predicted - forecast[0].predicted) / forecast[0].predicted if forecast[0].predicted > 0 else 0
        if growth_rate > 0.1:
            trend = "上升"
        elif growth_rate < -0.1:
            trend = "下降"
        else:
            trend = "平稳"
    else:
        trend = "平稳"

    return PredictionResponse(
        historical=historical,
        forecast=forecast,
        trend=trend,
        confidence=round(confidence, 2),
        method=method,
        data_source=data_source
    )


@router.get("/prediction/popular-categories")
async def get_category_prediction():
    """预测热门分类趋势"""
    categories = database.get_category_distribution()

    # 获取借阅历史统计
    borrow_stats = database.get_total_borrow_stats()

    # 基于当前数据预测下季度热门
    predictions = []
    for cat in categories[:5]:
        # 根据分类特点设置增长率
        if cat["category"] in ["工业技术", "计算机"]:
            growth = 1.15  # 技术类增长较快
        elif cat["category"] in ["文学", "艺术"]:
            growth = 1.05  # 文艺类稳定增长
        elif cat["category"] in ["经济", "管理"]:
            growth = 1.10  # 经管类中等增长
        else:
            growth = 1.02  # 其他类微增

        predictions.append({
            "category": cat["category"],
            "current": cat["count"],
            "predicted": int(cat["count"] * growth),
            "growth_rate": round((growth - 1) * 100, 1)
        })

    return {
        "predictions": predictions,
        "borrow_stats": borrow_stats,
        "recommendation": "建议增加工业技术类和计算机类图书采购，这些领域借阅需求增长较快"
    }


@router.get("/prediction/reader-analysis")
async def get_reader_analysis():
    """获取读者类型分析"""
    reader_distribution = database.get_reader_type_distribution()

    if not reader_distribution:
        return {
            "distribution": [],
            "message": "暂无读者类型数据，请运行爬虫获取"
        }

    total = sum(r["count"] for r in reader_distribution)

    analysis = []
    for r in reader_distribution:
        percentage = round(r["count"] / total * 100, 1) if total > 0 else 0
        analysis.append({
            "reader_type": r["reader_type"],
            "count": r["count"],
            "percentage": percentage
        })

    return {
        "distribution": analysis,
        "total_borrows": total,
        "message": "数据来源于图书馆真实借阅记录"
    }

