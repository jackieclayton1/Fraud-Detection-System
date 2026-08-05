from fastapi import FastAPI

app = FastAPI(
    title="Fraud Detection ML Service",
    description="Machine-learning inference service for fraud predictions.",
    version="0.1.0",
)


@app.get("/")
def root() -> dict[str, str]:
    return {"message": "Fraud detection ML service is running"}


@app.get("/health")
def health_check() -> dict[str, str]:
    return {
        "service": "fastapi-ml-service",
        "status": "healthy",
    }