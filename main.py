from fastapi import FastAPI
from routers import identity

app = FastAPI()
app.include_router(identity.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}
