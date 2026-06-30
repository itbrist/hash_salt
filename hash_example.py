from lib import hash_password

print(hash_password("123"))
print(hash_password("123" * 1000))  # 123123123123123123....123
print(hash_password("123" * 999 + "124"))  # 123123123123123123....124
print(hash_password("123"))
