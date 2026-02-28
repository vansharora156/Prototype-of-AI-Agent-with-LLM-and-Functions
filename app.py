from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from pydantic import BaseModel
import re
import os

app = FastAPI()

# Enable CORS for frontend interaction
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Agent Logic (Relocated from agent.py for the web version) ---

def add(a: int, b: int) -> int:
    return a + b

def subtract(a: int, b: int) -> int:
    return a - b

def llm_think(prompt: str):
    # Improved regex to find numbers correctly in various formats
    numbers = []
    for match in re.finditer(r"\b\d+\b", prompt):
        numbers.append(int(match.group()))
    
    prompt_lower = prompt.lower()
    
    # Priority check for arithmetic intent
    is_add = any(word in prompt_lower for word in ["add", "plus", "+", "sum", "total"])
    is_sub = any(word in prompt_lower for word in ["subtract", "minus", "-", "difference", "from"])

    if is_add and len(numbers) >= 2:
        return {"tool": "add", "arguments": {"a": numbers[0], "b": numbers[1]}}
    
    if is_sub and len(numbers) >= 2:
        # Special case for "subtract x from y"
        if "from" in prompt_lower and prompt_lower.index("from") > 0:
            return {"tool": "subtract", "arguments": {"a": numbers[1], "b": numbers[0]}}
        return {"tool": "subtract", "arguments": {"a": numbers[0], "b": numbers[1]}}

    return {"tool": None}

class AgentRequest(BaseModel):
    message: str

@app.get("/")
async def get_index():
    return FileResponse("index.html")

@app.post("/chat")
async def chat(request: AgentRequest):
    prompt = request.message
    decision = llm_think(prompt)
    
    if decision["tool"] == "add":
        result = add(**decision["arguments"])
        return {"response": f"I've calculated that {decision['arguments']['a']} + {decision['arguments']['b']} is {result}.", "type": "success"}
    
    elif decision["tool"] == "subtract":
        result = subtract(**decision["arguments"])
        return {"response": f"I've calculated that {decision['arguments']['a']} - {decision['arguments']['b']} is {result}.", "type": "success"}
    
    else:
        return {"response": "I'm sorry, I couldn't identify a valid arithmetic operation (add or subtract) with two numbers in your request.", "type": "error"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
