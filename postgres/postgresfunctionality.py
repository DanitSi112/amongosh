import datetime
from typing import Any

from sqlalchemy import select, update
from sqlalchemy.orm import Session

from postgres import MetadataTable, StatusEnum, engine


def create_db(username:str, db_name:str)->int:
    with Session(engine) as session:
        db = MetadataTable(db_name=db_name, username=username,status=StatusEnum.CREATED,
                    creation_time= datetime.datetime.now())
        session.flush()
        session.add(db)
        session.commit()#TODO find how to return db id

def get_db(db_id:int) -> dict[str,Any]|None:
    with Session(engine) as session:
        query = select(MetadataTable).where(MetadataTable.id == db_id)
        result = session.execute(query).scalars().one().__dict__
        if result == {}:
            return None
        else:
            result.pop('_sa_instance_state')
            result.pop('username')
            return result


def update_db(db_id:int):
  ...

def get_db_name_by_id(db_id:int)->str:
    with Session(engine) as session:
        query = select(MetadataTable).where(MetadataTable.id == db_id)
        result = session.execute(query).scalars().one().__dict__
        return result.get('db_name')

def get_db_manager_by_db_id(db_id:int)->str:
    with Session(engine) as session:
        query = select(MetadataTable).where(MetadataTable.id == db_id)
        result = session.execute(query).scalars().one().__dict__
        return result.get('username')

def delete_db(db_id:int):
    with Session(engine) as session:
        query = update(MetadataTable).where(MetadataTable.id == db_id).values(status=StatusEnum.DELETED)
        session.execute(query)
        session.commit()