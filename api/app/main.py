from fastapi import FastAPI

app = FastAPI(title="Mono Repo API", version="0.1.0")


@app.get("/", summary="Health check")
def read_root() -> dict[str, str]:
  """Return a friendly greeting that can be used as a health check."""
  return {"message": "Welcome to the FastAPI service"}
