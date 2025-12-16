from fastapi import FastAPI
from pydantic import BaseModel
app = FastAPI()
class Item(BaseModel):
    number: int = None
    name: str = None
@app.get("/")
def welcome():
    return {"message": "Welcome to the Flask API!"}
@app.post("/square")
def square_number(item: Item):
    if item.number is None:
        return {"error": "Please provide a number"}, 400
    return {"input": item.number, "output": item.number ** 2}
@app.post("/greet")
def greet(item: Item):
    if not item.name:
        return {"error": "Please provide a name"}, 400
    return {"greeting": f"Hello, {item.name}!"}
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)