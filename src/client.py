from fastapi import WebSocket
from fastapi import FastAPI

app = FastAPI()

async def connect():
    pass

@app.websocket()
async def send_msg(websocket: WebSocket):
    try:
        await websocket.accept()
        message = input()
        await websocket.send_text(message)
        print("message sent")
    except Exception as e:
        print(f"Error: {e}")


@app.websocket()
async def recv_message(websocket: WebSocket):
    try:
        await websocket.accept()
        message = websocket.receive_text()
        await websocket.send_text(message)
        print("message recieved and echoed")
    except Exception as e:
        print(f"Error: {e}")




async def disconnect():
    pass