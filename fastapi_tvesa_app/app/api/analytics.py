"""Analytics API routes."""
from fastapi import APIRouter, Request, Query
from app.services.analytics import AnalyticsService


router = APIRouter(prefix="/api/analytics", tags=["analytics"])


@router.get("/dashboard")
async def get_dashboard_analytics(request: Request) -> dict:
    """
    Get dashboard analytics metrics.

    Args:
        request: FastAPI request

    Returns:
        Dashboard metrics
    """
    metrics = AnalyticsService.get_dashboard_metrics()

    return {
        "success": True,
        "data": {
            "metrics": {
                "total_users": metrics.total_users,
                "active_sessions": metrics.active_sessions,
                "revenue": metrics.revenue,
                "conversion_rate": metrics.conversion_rate,
                "growth_rate": metrics.growth_rate
            },
            "user_trend": [
                {"timestamp": p.timestamp, "value": p.value}
                for p in AnalyticsService.get_user_trend(30)
            ],
            "revenue_trend": [
                {"timestamp": p.timestamp, "value": p.value}
                for p in AnalyticsService.get_revenue_trend(30)
            ]
        }
    }


@router.get("/trends")
async def get_analytics_trends(
    request: Request,
    days: int = Query(30, ge=7, le=365),
    metric: str = Query("users", pattern="^(users|revenue)$")
) -> dict:
    """
    Get analytics trends for a specific metric.

    Args:
        request: FastAPI request
        days: Number of days to include
        metric: Metric type (users or revenue)

    Returns:
        Trend data
    """
    if metric == "users":
        trend_data = AnalyticsService.get_user_trend(days)
    else:
        trend_data = AnalyticsService.get_revenue_trend(days)

    return {
        "success": True,
        "data": {
            "metric": metric,
            "days": days,
            "trend": [
                {"timestamp": p.timestamp, "value": p.value, "label": p.label}
                for p in trend_data
            ]
        }
    }


@router.get("/funnel")
async def get_conversion_funnel(request: Request) -> dict:
    """
    Get conversion funnel data.

    Args:
        request: FastAPI request

    Returns:
        Conversion funnel stages
    """
    stages = AnalyticsService.get_conversion_funnel()

    return {
        "success": True,
        "data": {
            "stages": stages,
            "total_visitors": stages[0]["value"] if stages else 0
        }
    }


@router.get("/features")
async def get_feature_usage(request: Request) -> dict:
    """
    Get feature usage statistics.

    Args:
        request: FastAPI request

    Returns:
        Feature usage data
    """
    features = AnalyticsService.get_feature_usage()

    return {
        "success": True,
        "data": features
    }


@router.get("/regions")
async def get_regional_distribution(request: Request) -> dict:
    """
    Get user distribution by region.

    Args:
        request: FastAPI request

    Returns:
        Regional distribution data
    """
    regions = AnalyticsService.get_regional_distribution()

    return {
        "success": True,
        "data": regions
    }


@router.get("/devices")
async def get_device_distribution(request: Request) -> dict:
    """
    Get user distribution by device.

    Args:
        request: FastAPI request

    Returns:
        Device distribution data
    """
    devices = AnalyticsService.get_device_distribution()

    return {
        "success": True,
        "data": devices
    }


@router.get("/pages")
async def get_top_pages(request: Request) -> dict:
    """
    Get top pages by views.

    Args:
        request: FastAPI request

    Returns:
        Top pages data
    """
    pages = AnalyticsService.get_top_pages()

    return {
        "success": True,
        "data": pages
    }


@router.get("/performance")
async def get_performance_metrics(request: Request) -> dict:
    """
    Get system performance metrics.

    Args:
        request: FastAPI request

    Returns:
        Performance metrics
    """
    metrics = AnalyticsService.get_performance_metrics()

    return {
        "success": True,
        "data": metrics
    }
