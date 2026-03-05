from curses.ascii import isdigit

from sqlalchemy import false

from mongo import mongoconnect

def _username_validate(username: str) -> bool:
    if len(username) < 3:
        return False
    else:
        return True

def _extract_user_number(username: str) -> int|None:
    current_user_nam: str = ""
    is_number: bool = True

    for char in username:
        if not char.isdigit():
            is_number = False
            current_user_nam = ""
        else:
            is_number = True
            current_user_nam += char

    if is_number:
        return int(current_user_nam)
    return None

def _validate_user_number(usernumber: int|None) -> int|None:
    if usernumber is None:
        return None
    elif len(str(usernumber)) < 2:
        return int("0" + str(usernumber))
    else:
        return int(usernumber)


def _create_database(db_name: str, username: str) -> bool|None:
    if _validate_user_number(_extract_user_number(username)) is None:
        return None
    else:
        deployment = mongoconnect.connection[username + '-' + db_name]
        deployment.create_collection("init collection")
        return True


def drop_database(db_name: str) -> None:
    mongoconnect.connection.drop_database(db_name)

