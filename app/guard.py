import re

class InputGuard:
    def __init__(self, max_token_limit: int = 2000):
        self.max_token_limit = max_token_limit
        # High-performance compiled regex matrix to catch malicious payloads
        self.injection_pattern = re.compile(
            r"(ignore previous instructions|system prompt|acting as|developer mode)", 
            re.IGNORECASE
        )

    async def is_safe(self, prompt: str) -> tuple[bool, str]:
        """
        Evaluates an incoming user prompt before proxying it to the LLM.
        Returns: (True, "Safe") OR (False, "Reason for block")
        """
        # STEP 1: Implement character-to-token length heuristic check
        # Standard engineering rule of thumb: 4 characters roughly equal 1 token
        estimated_tokens = len(prompt) / 4
        if estimated_tokens > self.max_token_limit:
            return False, "Prompt exceeds maximum token security threshold."

        # STEP 2: Execute the regular expression attack search
        if self.injection_pattern.search(prompt):
            return False, "Prompt injection vector detected."

        # STEP 3: If both security checkpoints pass, clear the input
        return True, "Safe"