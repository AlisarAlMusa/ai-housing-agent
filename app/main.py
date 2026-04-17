
from fastapi import FastAPI
from app.routers import router

app = FastAPI(
    title="AI Real Estate Agent",
    version="1.0"
)

# attach all routes
app.include_router(router)


@app.get("/")
def health_check():
    return {"status": "API is running"}




