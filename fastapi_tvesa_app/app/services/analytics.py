"""Analytics service with mock data generation."""
from dataclasses import dataclass
from typing import List, Dict
import random
from datetime import datetime, timedelta


@dataclass
class AnalyticsPoint:
    """Single analytics data point."""

    timestamp: str
    value: float
    label: str = ""


@dataclass
class DashboardMetrics:
    """Dashboard metrics snapshot."""

    total_users: int
    active_sessions: int
    revenue: float
    conversion_rate: float
    growth_rate: float


@dataclass
class TrendData:
    """Trend data for charts."""

    name: str
    data: list[dict]
    type: str = "line"


class AnalyticsService:
    """Analytics service with mock data."""

    @staticmethod
    def get_dashboard_metrics() -> DashboardMetrics:
        """Get current dashboard metrics."""
        return DashboardMetrics(
            total_users=random.randint(1000, 5000),
            active_sessions=random.randint(50, 200),
            revenue=round(random.uniform(10000, 50000), 2),
            conversion_rate=round(random.uniform(0.02, 0.08), 4),
            growth_rate=round(random.uniform(0.05, 0.30), 4)
        )

    @staticmethod
    def get_user_trend(days: int = 30) -> List:
        """Get user growth trend."""
        trend = []
        base_date = datetime.now() - timedelta(days=days)
        base_count = random.randint(500, 1000)

        for i in range(days):
            date = (base_date + timedelta(days=i)).strftime("%Y-%m-%d")
            # Simulate growth with random variance
            count = base_count + int(i * random.uniform(5, 15))
            trend.append(AnalyticsPoint(
                timestamp=date,
                value=float(count),
                label=f"{count} users"
            ))

        return trend

    @staticmethod
    def get_revenue_trend(days: int = 30) -> list[AnalyticsPoint]:
        """Get revenue trend."""
        trend = []
        base_date = datetime.now() - timedelta(days=days)

        for i in range(days):
            date = (base_date + timedelta(days=i)).strftime("%Y-%m-%d")
            # Simulate revenue with weekday/weekend pattern
            day_of_week = (base_date + timedelta(days=i)).weekday()
            base_revenue = 5000 if day_of_week < 5 else 3000  # More on weekdays
            revenue = base_revenue + random.uniform(-1000, 2000)
            trend.append(AnalyticsPoint(
                timestamp=date,
                value=round(revenue, 2),
                label=f"${revenue:.2f}"
            ))

        return trend

    @staticmethod
    def get_conversion_funnel() -> list[dict]:
        """Get conversion funnel stages."""
        stages = [
            {"stage": "Visitors", "value": 10000, "percentage": 100},
            {"stage": "Sign-ups", "value": 3500, "percentage": 35},
            {"stage": "Activated", "value": 2100, "percentage": 21},
            {"stage": "Paying", "value": 840, "percentage": 8.4},
        ]
        return stages

    @staticmethod
    def get_feature_usage() -> list[dict]:
        """Get feature usage statistics."""
        features = [
            {"name": "Dashboard", "usage": 95, "users": 4750},
            {"name": "Analytics", "usage": 78, "users": 3900},
            {"name": "Reports", "usage": 65, "users": 3250},
            {"name": "Settings", "usage": 55, "users": 2750},
            {"name": "Integrations", "usage": 42, "users": 2100},
            {"name": "API", "usage": 28, "users": 1400},
        ]
        return features

    @staticmethod
    def get_regional_distribution() -> list[dict]:
        """Get user distribution by region."""
        regions = [
            {"name": "North America", "value": 2500, "percentage": 40},
            {"name": "Europe", "value": 1500, "percentage": 24},
            {"name": "Asia Pacific", "value": 1200, "percentage": 19},
            {"name": "Latin America", "value": 600, "percentage": 10},
            {"name": "Africa", "value": 200, "percentage": 3},
        ]
        return regions

    @staticmethod
    def get_device_distribution() -> list[dict]:
        """Get user distribution by device."""
        devices = [
            {"name": "Desktop", "value": 3600, "percentage": 60},
            {"name": "Mobile", "value": 1800, "percentage": 30},
            {"name": "Tablet", "value": 600, "percentage": 10},
        ]
        return devices

    @staticmethod
    def get_top_pages() -> list[dict]:
        """Get top pages by views."""
        pages = [
            {"page": "/dashboard", "views": 15000, "unique": 5000},
            {"page": "/analytics", "views": 12000, "unique": 4000},
            {"page": "/users", "views": 9000, "unique": 3000},
            {"page": "/settings", "views": 6000, "unique": 2000},
            {"page": "/profile", "views": 4500, "unique": 1500},
        ]
        return pages

    @staticmethod
    def get_performance_metrics() -> dict:
        """Get system performance metrics."""
        return {
            "avg_response_time_ms": round(random.uniform(100, 500), 2),
            "error_rate": round(random.uniform(0.001, 0.01), 4),
            "uptime_percentage": round(random.uniform(99.5, 99.99), 2),
            "cpu_usage": round(random.uniform(20, 60), 1),
            "memory_usage": round(random.uniform(40, 80), 1),
        }
