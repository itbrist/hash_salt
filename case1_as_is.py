from pprint import pprint

from user_input import USER_IMPUT_NAME_TO_PASSWORD

db_data = list()
for name, password in USER_IMPUT_NAME_TO_PASSWORD.items():
    db_data.append(dict(name=name, password=password))

print("db was stolen:")
pprint(db_data)
