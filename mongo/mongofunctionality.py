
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

def _create_valid_username(username: str) -> str|None:
    user_number = _extract_user_number(username)
    if user_number is None:
        return None
    else:
        new_username:str = username.replace(str(user_number), "")
        user =new_username + str(_validate_user_number(user_number))
        return user


def create_database(db_name: str, username: str) -> bool|None:
    valid_username = _create_valid_username(username)
    if valid_username is None:
        return None
    else:
        deployment = mongoconnect.connection[valid_username + '-' + db_name]
        deployment.create_collection("init collection")
        return True

def get_username_by_dbname(db_name)->str:
    user_name:str = ""
    for char in db_name:
        if char == '-':
            return user_name
        user_name += char
    return user_name


def drop_database(db_name: str) -> None:
    mongoconnect.connection.drop_database(db_name)

