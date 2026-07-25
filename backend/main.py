from fastapi import FastAPI

app = FastAPI(title="Zenth API")

@app.get("/")
def root():
    return {"message": "Zenth backend is running", "status": "ok"}

@app.get("/health")
def health():
    return {"status": "healthy"}
