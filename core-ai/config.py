from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    app_name: str = "AutoForge-X Core"
    env: str = "production"
    
    # AI Engine
    openai_api_key: Optional[str] = None
    
    # Infrastructure
    redis_host: str = "localhost"
    redis_port: int = 6379
    
    # Execution Limits
    sandbox_mem_limit: str = "128m"
    sandbox_cpu_limit: float = 0.5
    
    class Config:
        env_file = ".env"

settings = Settings()
