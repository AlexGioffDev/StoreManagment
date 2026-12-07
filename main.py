from fastapi import FastAPI

from config.database import Base, engine
from entity import product_entity, stock_movement_entity, user_entity  # noqa: F401
from routes.auth import router as auth_router
from routes.products import router as product_router
from routes.users import router as users_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Store Management API",
    description="REST API for store and warehouse management",
    version="0.1.0",
)

app.include_router(auth_router)
app.include_router(users_router)
app.include_router(product_router)


@app.get("/", tags=["Health"])
def heatlh():
    return {
        "status": "online",
        "message": "Store Management API is running",
    }
