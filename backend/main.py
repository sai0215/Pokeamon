from fastapi import FastAPI

app = FastAPI(title="Gitams Backend API")


@app.get("/health")
async def health_check():
    return {"status": "ok"}


# For local debugging only:
#   uvicorn main:app --reload


