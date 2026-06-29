import os
from pprint import pprint

from lib import hash_password_with_salt
from user_input import USER_IMPUT_NAME_TO_PASSWORD

db_data = list()
for name, password in USER_IMPUT_NAME_TO_PASSWORD.items():
    salt = os.urandom(16)
    db_data.append(
        dict(
            name=name,
            password_hash=hash_password_with_salt(password, salt),
            salt=salt.hex(),
        )
    )

print("db was stolen:")
pprint(db_data)
