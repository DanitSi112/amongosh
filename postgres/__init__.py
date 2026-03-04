import datetime

import sqlalchemy
from sqlalchemy import Sequence, String, Enum, DateTime
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column

from postgres.status import StatusEnum

metadata = sqlalchemy.MetaData()

class Base(DeclarativeBase):
    pass

class MetadataTable(Base):
    __tablename__ = 'metadata'
    id: Mapped[int] = mapped_column(Sequence("id_seq"),primary_key=True)
    db_name: Mapped[str] = mapped_column(String(50))
    status: Mapped[Enum] = mapped_column(Enum(StatusEnum))
    username: Mapped[str] = mapped_column(String(100))
    creation_time: Mapped[datetime.datetime] = mapped_column(DateTime)

engine = sqlalchemy.create_engine('postgresql+psycopg2://postgres:postgres@localhost:5432/metadata_db')
Base.metadata.create_all(engine)