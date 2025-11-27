from fastapi import FastAPI
from app.database import Base, engine
from app.bank.router import router as bank_router

# Create DB tables
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Bank Operations")

# Include routers
app.include_router(bank_router, prefix="/bank", tags=["Bank"])

@app.get("/")
def home():
    return {"message": "Bank API is running"}
