import datetime

from sqlalchemy.orm import Session

from postgres import MetadataTable, StatusEnum, engine


def create_db(username:str, db_name:str):
    with Session(engine) as session:
        db = MetadataTable(db_name=db_name, username=username,status=StatusEnum.CREATED,
                    creation_time= datetime.datetime.now())
        session.add(db)
        session.commit()