from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from app.config import settings
from app.guard import InputGuard
from app.client import LLMClient  # 1. Import your new client module

# Initialize the FastAPI application
app = FastAPI(title=settings.APP_NAME)

# Instantiate your security guard and the outbound LLM client
guard = InputGuard(max_token_limit=settings.DEFAULT_MAX_TOKEN_LIMIT)
client = LLMClient()  # 2. Create the global client instance

class ChatPromptRequest(BaseModel):
    prompt: str

@app.post("/v1/chat/completions")
async def process_chat_completion(request: ChatPromptRequest):
    """
    Intercepts, guards, and forwards traffic to the cloud provider.
    """
    # Run the user prompt through your async security checkpoints
    is_safe, reason = await guard.is_safe(request.prompt)
    
    # If the guard trips the firewall wire, halt the request instantly
    if not is_safe:
        raise HTTPException(status_code=400, detail=reason)
        
    # 3. Forward the safe prompt to the live third-party cloud provider
    response_data = await client.send_completion(request.prompt)
    return response_data