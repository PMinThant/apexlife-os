from fastapi import FastAPI

app = FastAPI()


@app.get("/goals")
def get_goals():
    return [
        {
            "id": 1,
            "title": "Emergency Fund"
        }
    ]