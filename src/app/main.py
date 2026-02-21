from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"message": "Hello World"}


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


def square_number(number: int) -> int:
    return number * number


@app.get("/square/{number}")
async def get_square(number: int):
    result = square_number(number)
    return {"number": number, "square": result}