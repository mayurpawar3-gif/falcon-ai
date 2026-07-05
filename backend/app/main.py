from fastapi import FastAPI

app = FastAPI(
    title="Falcon Core",
    version="0.1.0",
    description="AI Powered Intraday Trading Intelligence Platform"
)


@app.get("/")
async def root():
    return {
        "message": "Welcome to Falcon Core"
    }


@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "service": "Falcon Core",
        "version": "0.1.0"
    }