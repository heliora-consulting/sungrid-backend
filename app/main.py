from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.api.v1.endpoints import sizing

app = FastAPI(title="SunGrid API", version="0.1.0")

# CORS (Allow Frontend to connect)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register Routes
app.include_router(sizing.router, prefix="/api/v1/sizing", tags=["PV Sizing"])

@app.get("/health")
def health_check():
    return {"status": "operational", "service": "backend"}
