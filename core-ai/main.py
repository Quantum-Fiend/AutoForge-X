from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
from orchestrator import AutoForgeOrchestrator
from logger import logger
from config import settings

app = FastAPI(title=settings.app_name)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = AutoForgeOrchestrator()

class BuildRequest(BaseModel):
    prompt: str
    language_preference: str = "Python" # Assuming this is still needed or prompt covers it

@app.get("/health")
def health_check():
    return {"status": "Sovereign-Tier-Active", "engine": settings.app_name}

@app.post("/build")
async def start_build(request: BuildRequest, background_tasks: BackgroundTasks):
    logger.info(f"Build sequence initiated for prompt: {request.prompt[:100]}")
    # Start the multi-agent graph in the background
    background_tasks.add_task(orchestrator.run, request.prompt, request.language_preference)
    logger.info("Build sequence started as background task.")
    return {"message": "Project generation started", "prompt": request.prompt}

@app.get("/status/{project_id}")
async def get_status(project_id: str):
    # This would typically fetch from Redis/DB
    return {"project_id": project_id, "status": "processing"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
