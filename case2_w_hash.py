from pprint import pprint

from lib import hash_password
from user_input import USER_IMPUT_NAME_TO_PASSWORD

db_data = list()
for name, password in USER_IMPUT_NAME_TO_PASSWORD.items():
    db_data.append(dict(name=name, password_hash=hash_password(password)))

print("db was stolen:")
pprint(db_data)
