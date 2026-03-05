from fastapi import FastAPI
import uvicorn

from fast_api.routes.deployment import  deploymentrouter

app = FastAPI()

app.include_router(deploymentrouter)

if __name__ == '__main__':
    uvicorn.run(app, host="localhost", port=8080)

# See PyCharm help at https://www.jetbrains.com/help/pycharm/
