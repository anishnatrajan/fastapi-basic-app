from fastapi import FastAPI, Query

app = FastAPI(
    title="My First FastAPI App",
    description="A simple web API with a welcome route, path parameter, and query parameter.",
    version="0.1.0",
)


@app.get("/")
def read_root():
  return {"message": "Welcome to my first FastAPI app!"}


@app.get("/greet/{name}")
def greet_user(
    name: str,
    greeting: str = Query(
        default="Hello", description="Optional greeting word"
    ),
):
  return {"greeting": f"{greeting}, {name}!", "name": name}


@app.get("/search")
def search_items(
    q: str = Query(..., min_length=1, description="Required search term"),
    limit: int = Query(
        default=5, ge=1, le=50, description="Max number of results"
    ),
):
  return {"query": q, "limit": limit}