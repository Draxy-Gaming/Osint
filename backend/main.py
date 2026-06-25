from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from typing import List
import json
import asyncio

from models import Event, EventCreate

app = FastAPI(title="Sinth OS API", version="0.1.0")

class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        self.active_connections.remove(websocket)

    async def broadcast(self, message: str):
        for connection in self.active_connections:
            await connection.send_text(message)

manager = ConnectionManager()

# In-memory store for MVP
MOCK_EVENTS = []

@app.get("/")
def read_root():
    return {"message": "Welcome to Sinth OS API"}

@app.get("/events", response_model=List[Event])
def get_events():
    return MOCK_EVENTS

@app.post("/events", response_model=Event)
async def create_event(event_in: EventCreate):
    import uuid
    new_event = Event(id=str(uuid.uuid4()), **event_in.dict())
    MOCK_EVENTS.append(new_event)

    # Broadcast to connected WebSocket clients
    await manager.broadcast(new_event.json())

    return new_event

@app.websocket("/live")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            # We just keep connection open, broadcasting is handled by create_event
            data = await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)