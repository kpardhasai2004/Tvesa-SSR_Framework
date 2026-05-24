"""FastAPI application with Tvesa integration."""
import logging
from fastapi import FastAPI, Request, HTTPException, status
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles

from app.config.settings import settings as app_settings
from app.middleware.auth import AuthMiddleware
from app.api import auth, users, analytics
from app.websocket import notifications
from app.pages.home import render_home_page
from app.pages.login import render_login_page
from app.pages.dashboard import render_dashboard_page
from app.pages.profile import render_profile_page
from app.pages.settings import render_settings_page
from app.pages.analytics import render_analytics_page
from app.pages.users import render_users_page
from app.services.users import UserService

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Create FastAPI application
app = FastAPI(
    title=app_settings.api_title,
    version=app_settings.api_version,
    description=app_settings.api_description,
    debug=app_settings.debug
)

# Mount static files
from pathlib import Path
from fastapi.staticfiles import StaticFiles

BASE_DIR = Path(__file__).resolve().parent

app.mount(
    "/static",
    StaticFiles(directory=BASE_DIR / "static"),
    name="static"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=app_settings.allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Authentication middleware
@app.middleware("http")
async def auth_middleware(request: Request, call_next: callable):
    """Apply authentication middleware."""
    middleware = AuthMiddleware.create_auth_middleware()
    return await middleware(request, call_next)


# Include API routers
app.include_router(auth.router)
app.include_router(users.router)
app.include_router(analytics.router)
app.include_router(notifications.router)


# Page routes
@app.get("/", response_class=HTMLResponse)
async def home_page() -> str:
    """Render home page."""
    return render_home_page()


@app.get("/login", response_class=HTMLResponse)
async def login_page() -> str:
    """Render login page."""
    return render_login_page()


@app.get("/dashboard", response_class=HTMLResponse)
async def dashboard_page(request: Request) -> str:
    """Render dashboard page."""
    user = getattr(request.state, "user", None)
    if not user:
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"detail": "Unauthorized"}
        )

    username = user.get("username", "User")
    return render_dashboard_page(username=username)


@app.get("/analytics", response_class=HTMLResponse)
async def analytics_page(request: Request) -> str:
    """Render analytics page."""
    user = getattr(request.state, "user", None)
    if not user:
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"detail": "Unauthorized"}
        )

    username = user.get("username", "User")
    return render_analytics_page(username=username)


@app.get("/users", response_class=HTMLResponse)
async def users_page(request: Request) -> str:
    """Render users page."""
    user = getattr(request.state, "user", None)
    if not user:
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"detail": "Unauthorized"}
        )

    username = user.get("username", "User")
    return render_users_page(username=username)


@app.get("/profile", response_class=HTMLResponse)
async def profile_page(request: Request) -> str:
    """Render profile page."""
    user = getattr(request.state, "user", None)
    if not user:
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"detail": "Unauthorized"}
        )

    # Get full user info
    user_obj = UserService.get_user_by_id(user.get("user_id"))
    username = user_obj.username if user_obj else "User"
    email = user_obj.email if user_obj else ""

    return render_profile_page(username=username, email=email)


@app.get("/settings", response_class=HTMLResponse)
async def settings_page(request: Request) -> str:
    """Render settings page."""
    user = getattr(request.state, "user", None)
    if not user:
        return JSONResponse(
            status_code=status.HTTP_401_UNAUTHORIZED,
            content={"detail": "Unauthorized"}
        )

    username = user.get("username", "User")
    return render_settings_page(username=username)


# Health check
@app.get("/health")
async def health_check() -> dict:
    """Health check endpoint."""
    return {
        "status": "ok",
        "service": "tvesa-dashboard-api",
        "version": app_settings.api_version
    }


# Error handlers
@app.exception_handler(HTTPException)
async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
    """Handle HTTP exceptions."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "success": False,
            "detail": exc.detail
        }
    )


@app.exception_handler(Exception)
async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle general exceptions."""
    logger.error(f"Unhandled exception: {exc}", exc_info=True)

    if app_settings.debug:
        raise exc

    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "success": False,
            "detail": "Internal server error"
        }
    )


# Startup event
@app.on_event("startup")
async def startup_event() -> None:
    """Application startup."""
    logger.info(f"Starting Tvesa Dashboard API v{app_settings.api_version}")
    logger.info(f"Environment: {app_settings.environment}")
    logger.info(f"Debug: {app_settings.debug}")
    
    # Initialize mock data
    UserService._init_mock_data()
    logger.info("Mock data initialized")


# Shutdown event
@app.on_event("shutdown")
async def shutdown_event() -> None:
    """Application shutdown."""
    logger.info("Shutting down Tvesa Dashboard API")


# Root path
@app.get("/api", response_model=dict)
async def api_root() -> dict:
    """API root endpoint."""
    return {
        "service": "Tvesa Dashboard API",
        "version": app_settings.api_version,
        "endpoints": {
            "auth": "/api/auth",
            "users": "/api/users",
            "analytics": "/api/analytics",
            "websocket": "/ws/notifications"
        }
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=app_settings.debug
    )
