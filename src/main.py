from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def root():
    return {"message": "Hi"}

@app.get("/contact")
def contact():
    return {"message":"Contact now"}