from fastapi import FastAPI


app = FastAPI(title="Job Market Intelligence Dashboard")


@app.get("/")
def read_root():
    return {"status": "Job Market Intelligence API is running"}
