
from fastapi import FastAPI,HTTPException,APIRouter
from mongo import mongofunctionality
from postgres import postgresfunctionality
deploymentrouter = APIRouter(prefix="/deployments")

@deploymentrouter.post("")
def create_db(db_name:str,username:str):
    if mongofunctionality.create_database(db_name,username) is None:
        raise HTTPException(status_code=404, detail="invalid username")
    else:
        mongofunctionality.create_database(db_name,username)
        postgresfunctionality.create_db(username, db_name)#TODO find how to get raw id
        raise HTTPException(status_code=201, detail="Database created successfully")#TODO return id of db in postgres



@deploymentrouter.get("/{deployment_id}")
def get_db(deployment_id:int):
  if postgresfunctionality.get_db(deployment_id) is None:
      raise HTTPException(status_code=404, detail="invalid deployment id")
  else:
      return postgresfunctionality.get_db(deployment_id)

