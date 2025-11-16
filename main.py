from fastapi import FastAPI

import utils.transport
import utils.session
app = FastAPI()


@app.get("/")
async def root():
    return {"message": "Hello World"}