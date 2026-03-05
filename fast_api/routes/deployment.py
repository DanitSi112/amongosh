
from fastapi import FastAPI,HTTPException,APIRouter
from mongo import mongofunctionality
from postgres import postgresfunctionality
deploymentrouter = APIRouter(prefix="/deployments")

@deploymentrouter.post("")
def create_db(db_name:str,username:str):
    db_creation = mongofunctionality.create_database(db_name,username)
    if db_creation is None:
        raise HTTPException(status_code=404, detail="invalid username")
    else:
        postgresfunctionality.create_db(username, db_name)#TODO find how to get raw id
        raise HTTPException(status_code=201, detail="Database created successfully")#TODO return id of db in postgres



@deploymentrouter.get("/{deployment_id}")
def get_db(deployment_id:int):
  if postgresfunctionality.get_db(deployment_id) is None:
      raise HTTPException(status_code=404, detail="invalid deployment id")
  else:
      return postgresfunctionality.get_db(deployment_id)

@deploymentrouter.put('/{deployment_id}')
def update_db_name(deployment_id:int,new_db_name:str):
    pass

@deploymentrouter.delete('/{deployment_id}')
def delete_db(deployment_id:int):
    pass

@deploymentrouter.get('/connection_string/{deployment_id}')
def get_connection_string(deployment_id:int):
    pass



