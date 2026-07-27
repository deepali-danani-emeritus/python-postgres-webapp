from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello World from Emeritus Edge!"} 

@app.get("/health")
async def health():
    return {"status": "healthy"}
