import aiohttp
from app.config import settings

class LLMClient:
    """
    High-performance asynchronous network client dedicated to executing 
    outbound communications with third-party LLM provider endpoints.
    """
    def __init__(self):
        # Establish the target API route and authorize the header token payload
        self.url = "https://api.openai.com/v1/chat/completions"
        self.headers = {
            "Authorization": f"Bearer {settings.OPENAI_API_KEY}",
            "Content-Type": "application/json"
        }

    async def send_completion(self, prompt: str) -> dict:
        """
        Dispatches a secure, asynchronous POST request forwarding the prompt payload.
        """
        # Construct the official standard payload format required by the provider
        payload = {
            "model": "gpt-4o-mini",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7
        }
        
        # Open an asynchronous network session pool
        async with aiohttp.ClientSession() as session:
            # Dispatch the request out to the cloud provider
            async with session.post(self.url, headers=self.headers, json=payload) as response:
                # If the provider drops an error, capture it immediately
                if response.status != 200:
                    error_text = await response.text()
                    return {"error": f"Cloud provider returned status {response.status}", "details": error_text}
                
                # Parse the successful stream back into native dictionary format
                return await response.json()