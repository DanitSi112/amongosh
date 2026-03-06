from fastapi import FastAPI, HTTPException, APIRouter
from mongo import mongofunctionality
from postgres import postgresfunctionality

deploymentrouter = APIRouter(prefix="/deployments")


@deploymentrouter.post("")
def create_db(db_name: str, username: str):
    db_creation = mongofunctionality.create_database(db_name, username)
    if db_creation is None:
        raise HTTPException(status_code=404, detail="invalid username")
    else:
        postgresfunctionality.create_db(username, db_name)  #TODO find how to get raw id
        raise HTTPException(status_code=201, detail="Database created successfully")  #TODO return id of db in postgres


@deploymentrouter.get("/{deployment_id}")
def get_db(deployment_id: int):
    if postgresfunctionality.get_db(deployment_id) is None:
        raise HTTPException(status_code=404, detail="invalid deployment id")
    else:
        return postgresfunctionality.get_db(deployment_id)


@deploymentrouter.put('/{deployment_id}')
def update_db_name(deployment_id: int, new_db_name: str):
    pass


@deploymentrouter.delete('/{deployment_id}')
def delete_db(deployment_id: str, username: str):
    int_deployment_id = int(deployment_id)
    db = postgresfunctionality.get_db_name_by_id(int_deployment_id)
    user = postgresfunctionality.get_db_manager_by_db_id(int_deployment_id)
    if user == username:
        mongodb_name = user + '-' + db
        mongofunctionality.drop_database(mongodb_name)
        postgresfunctionality.delete_db(int_deployment_id)
        raise HTTPException(status_code=200, detail="db deleted successfully")
    else:
        raise HTTPException(status_code=404, detail="invalid username")


@deploymentrouter.get('/connection_string/{deployment_id}')
def get_connection_string(deployment_id: int):
    pass
