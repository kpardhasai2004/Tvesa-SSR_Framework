"""WebSocket notifications endpoint."""
import json
import asyncio
from fastapi import APIRouter, WebSocket, WebSocketDisconnect
from app.config.constants import NotificationType
from app.config.settings import settings


router = APIRouter(prefix="/ws", tags=["websocket"])

# Active WebSocket connections
active_connections: set[WebSocket] = set()


class ConnectionManager:
    """Manage WebSocket connections."""

    def __init__(self) -> None:
        """Initialize connection manager."""
        self.active_connections: list[WebSocket] = []

    async def connect(self, websocket: WebSocket) -> None:
        """
        Accept a new WebSocket connection.

        Args:
            websocket: WebSocket connection
        """
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket) -> None:
        """
        Remove a WebSocket connection.

        Args:
            websocket: WebSocket connection
        """
        self.active_connections.remove(websocket)

    async def broadcast(self, message: dict) -> None:
        """
        Broadcast message to all connected clients.

        Args:
            message: Message to broadcast
        """
        disconnected = []

        for connection in self.active_connections:
            try:
                await connection.send_json(message)
            except Exception:
                disconnected.append(connection)

        # Clean up disconnected clients
        for connection in disconnected:
            self.disconnect(connection)

    async def send_personal(self, websocket: WebSocket, message: dict) -> None:
        """
        Send message to specific connection.

        Args:
            websocket: Target WebSocket connection
            message: Message to send
        """
        try:
            await websocket.send_json(message)
        except Exception:
            self.disconnect(websocket)


manager = ConnectionManager()


@router.websocket("/notifications")
async def websocket_notifications(websocket: WebSocket) -> None:
    """
    WebSocket endpoint for real-time notifications.

    Args:
        websocket: WebSocket connection
    """
    await manager.connect(websocket)

    try:
        # Send initial connection message
        await manager.send_personal(
            websocket,
            {
                "type": NotificationType.MESSAGE,
                "message": "Connected to notifications",
                "timestamp": None
            }
        )

        # Listen for messages
        while True:
            data = await websocket.receive_text()

            try:
                message = json.loads(data)
                message_type = message.get("type", NotificationType.MESSAGE)

                # Handle different message types
                if message_type == "heartbeat":
                    await manager.send_personal(
                        websocket,
                        {"type": "heartbeat_ack", "timestamp": None}
                    )
                elif message_type == "broadcast":
                    # Broadcast to all clients
                    await manager.broadcast({
                        "type": message_type,
                        "message": message.get("message", ""),
                        "timestamp": None
                    })
                else:
                    # Echo message back
                    await manager.send_personal(
                        websocket,
                        {
                            "type": message_type,
                            "message": message.get("message", ""),
                            "timestamp": None
                        }
                    )
            except json.JSONDecodeError:
                await manager.send_personal(
                    websocket,
                    {
                        "type": NotificationType.ERROR,
                        "message": "Invalid JSON format",
                        "timestamp": None
                    }
                )

    except WebSocketDisconnect:
        manager.disconnect(websocket)


async def send_notification(
    notification_type: str,
    message: str,
    user_id: int = None
) -> None:
    """
    Send notification to connected clients.

    Args:
        notification_type: Type of notification
        message: Notification message
        user_id: Optional specific user ID
    """
    await manager.broadcast({
        "type": notification_type,
        "message": message,
        "user_id": user_id,
        "timestamp": None
    })


async def send_alert(
    alert_type: str,
    message: str,
    severity: str = "info"
) -> None:
    """
    Send alert notification.

    Args:
        alert_type: Alert type
        message: Alert message
        severity: Alert severity (info, warning, error)
    """
    await manager.broadcast({
        "type": NotificationType.ALERT,
        "alert_type": alert_type,
        "message": message,
        "severity": severity,
        "timestamp": None
    })
