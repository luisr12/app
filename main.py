from fastapi import FastAPI

app = FastAPI()

@app.get("/hello")
def hello_world():
    return {"message": "Hello World"}

@app.get("/goodbye")
def goodbye_world():
    return {"message": "Goodbye World"}
