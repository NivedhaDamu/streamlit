
from fastapi import FastAPI

# Create FastAPI application
app = FastAPI()

# Root endpoint
@app.get("/")
def home():
    return {"message": "Hello, FastAPI"}

# Greeting endpoint with path parameter
@app.get("/greet/{name}")
def greet(name: str):
    return {
        "message": f"Hello, {name}! Welcome to FastAPI."
    }
