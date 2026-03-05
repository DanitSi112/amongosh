from fastapi import APIRouter, FastAPI

from fast_api.routes.deployment import deploymentrouter


app = FastAPI()
app.include_router(deploymentrouter)
v1router = APIRouter()