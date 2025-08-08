from fastapi import FastAPI, Request
import uvicorn

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to Girls' Safety AI App MCP server!"}

@app.post("/puch")
async def handle_puch(request: Request):
    data = await request.json()
    user_input = data.get("input")
    reply = f"You said: {user_input}"
    return {"response": reply, "status": "success"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
