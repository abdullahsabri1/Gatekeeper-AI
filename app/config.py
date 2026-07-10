from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    """
    Production-grade system configuration blueprint.
    Automatically reads and validates environment variables from a local .env file.
    """
    # Application Metadata
    APP_NAME: str = "LLM-Gatekeeper-AI"
    PORT: int = 8000
    
    # Core Security Configurations
    DEFAULT_MAX_TOKEN_LIMIT: int = 2000
    
    # Critical Cloud Credentials (Required)
    OPENAI_API_KEY: str

    class Config:
        # Directs Pydantic to search the root directory for a hidden configuration file
        env_file = ".env"
        # Tells Pydantic to ignore any extra text files and focus purely on these variables
        extra = "ignore"

# Instantiate the settings object to load variables into system memory immediately
settings = Settings()