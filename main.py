from fastapi import FastAPI

app = FastAPI()

#When Fast API receives a request(GET method url), searches through all 
#   path operations and finds the first match
#   -> If two root paths exist, selects first match

#root path
@app.get("/")
async def root():
    return {"message": "Hello World"}

