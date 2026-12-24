from fastapi import FastAPI
from fastapi.responses import FileResponse
app=FastAPI()

@app.get("/")
def index():
    return FileResponse("../index.html")
@app.get("/test")
def test():
    return FileResponse("../contacts.html")