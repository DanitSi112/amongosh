from mongo import mongoconnect


def create_database(db_name: str, username: str) -> None:
    deployment = mongoconnect.connection[username + '-' + db_name]
    deployment.create_collection("init collection")


def drop_database(db_name: str) -> None:
    mongoconnect.connection.drop_database(db_name)

