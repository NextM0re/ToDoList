from fastapi import FastAPI

from .features.identity.router import router as identity_router

app = FastAPI()
app.include_router(identity_router)


@app.get("/")
async def root():
    return {"message": "Hello World"}
