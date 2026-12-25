from fastapi import FastAPI
from fastsvelte import FastSvelte

app = FastAPI()

@app.get("/api/message")
def get_message():
    return {"message": "Hello!"}

FastSvelte(app)
